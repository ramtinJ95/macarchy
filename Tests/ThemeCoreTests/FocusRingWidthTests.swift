import Foundation
import TestSupport
import Testing

@testable import ThemeCore

struct FocusRingWidthTests {
  private let source = URL(filePath: "/fixtures/profile.toml")

  @Test func omittedWidthDefaultsToFive() throws {
    for suffix in ["", "[focus_ring]\nprovider = 'lean'\n"] {
      let profile = try PortableProfileLoader().decode(
        "schema_version = 1\n" + suffix, source: source)
      #expect(profile.environment.focusRingOptions.width == 5)
    }
  }

  @Test(arguments: ["1", "2.5", "5", "5.0"])
  func acceptsNumericInclusiveBoundsAndFractionalPoints(_ value: String) throws {
    let profile = try PortableProfileLoader().decode(
      "schema_version = 1\n[focus_ring]\nprovider = 'lean'\nwidth = " + value, source: source)
    #expect(profile.environment.focusRing == .lean)
    #expect(profile.environment.focusRingOptions.width == Double(value))
  }

  @Test(arguments: ["0", "-1", "0.999", "5.001", "100", "nan", "inf", "-inf", "'5'", "true", "[5]"])
  func rejectsBadWidthExplicitlyEvenWhenDisabled(_ value: String) {
    do {
      _ = try PortableProfileLoader().decode(
        "schema_version = 1\n[focus_ring]\nprovider = 'disabled'\nwidth = " + value, source: source)
      Issue.record("accepted invalid width \(value)")
    } catch {
      #expect(String(describing: error).contains("width"))
    }
  }

  @Test func widthLayersIndependentlyOfProviderAndRecordsItsOrigin() throws {
    let root = try makeTemporaryDirectory(named: "focus-width-layers")
    defer { try? FileManager.default.removeItem(at: root) }
    let portable = root.appending(path: "profile.toml")
    let machine = root.appending(path: "machine.toml")
    try Data("schema_version = 1\n[focus_ring]\nprovider = 'lean'\nwidth = 4\n".utf8).write(
      to: portable)
    try Data("schema_version = 1\n[focus_ring]\nwidth = 2.5\n".utf8).write(to: machine)
    let result = try PortableProfileLoader().load(
      portableAt: portable, portableRequired: true, machineAt: machine, machineRequired: true)
    #expect(result.profile.environment.focusRing == .lean)
    #expect(result.profile.environment.focusRingOptions.width == 2.5)
    #expect(result.fieldOrigins["focus_ring.provider"] == .portable)
    #expect(result.fieldOrigins["focus_ring.width"] == .machine)
  }

  @Test func widthFlowsThroughTheSealedEnvironmentGenerationAndNativeStartup() throws {
    let root = try makeTemporaryDirectory(named: "focus-width-generation")
    defer { try? FileManager.default.removeItem(at: root) }
    let store = EnvironmentGenerationStore(stateRoot: root)
    let composer = EnvironmentConfigurationComposer()
    let resources = repositoryRoot.appending(path: "Environment")
    #expect(try BordersPalette.appliedWidth(root: root) == 5)
    var profile = PortableProfile.defaults
    profile.environment.focusRing = .lean
    let initial = try composer.compose(resourcesRoot: resources, profile: profile, stateRoot: root)
    let staged = try store.stage(initial)
    try store.select(staged.manifest.generationID)
    #expect(try BordersPalette.appliedWidth(root: root) == 5)
    profile.environment.focusRingOptions.width = 2.5
    // Editing intent alone cannot change an applied setting.
    #expect(try BordersPalette.appliedWidth(root: root) == 5)
    let changed = try composer.compose(resourcesRoot: resources, profile: profile, stateRoot: root)
    #expect(initial.inputDigest != changed.inputDigest)
    #expect(initial.renderedDigest != changed.renderedDigest)
    #expect(store.inspect(expected: changed).status == .drifted)
    let next = try store.stage(changed)
    try store.select(next.manifest.generationID)
    #expect(try BordersPalette.appliedWidth(root: root) == 2.5)
    #expect(store.inspect(expected: changed).status == .current)
    let startup = try #require(
      changed.artifacts.first { $0.path == BordersConfiguration.artifactPath })
    #expect(startup.textContents?.contains("width=5.0") == true)
    #expect(
      BordersPalette(generationID: "g", themeID: "t", accent: "#123456", width: 2.5)
        .arguments.contains("width=5.0"))

    // Pre-width applied generations deliberately use the default; present bad
    // settings must fail, not disappear behind that migration default.
    let legacy = EnvironmentComposition(
      profile: changed.profile,
      artifacts: changed.artifacts.filter { $0.path != FocusRingProfileOptions.artifactPath },
      kittyOverrideURL: changed.kittyOverrideURL, zshHookURL: changed.zshHookURL,
      zshHookDigest: changed.zshHookDigest, starshipBehaviorURL: changed.starshipBehaviorURL,
      atuinConfigurationURL: changed.atuinConfigurationURL,
      neovimConfigurationURL: changed.neovimConfigurationURL,
      renderedDigest: "legacy-width", inputDigest: "legacy-width")
    let legacyStaged = try store.stage(legacy)
    try store.select(legacyStaged.manifest.generationID)
    #expect(try BordersPalette.appliedWidth(root: root) == 5)

    profile.environment.focusRingOptions.width = 99
    let bad = try composer.compose(resourcesRoot: resources, profile: profile, stateRoot: root)
    let badStaged = try store.stage(bad)
    try store.select(badStaged.manifest.generationID)
    #expect(throws: (any Error).self) { try BordersPalette.appliedWidth(root: root) }
    profile.environment.focusRing = .disabled
    let disabled = try composer.compose(resourcesRoot: resources, profile: profile, stateRoot: root)
    #expect(!disabled.artifacts.contains { $0.path == FocusRingProfileOptions.artifactPath })
  }
}
