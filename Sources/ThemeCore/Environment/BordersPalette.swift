import Foundation

/// One appearance contract for the bounded preview, native startup and live adapter.
package struct BordersPalette: Equatable, Sendable {
  package let generationID: String
  package let themeID: String
  package let accent: String
  package let width: Double

  package init(
    generationID: String, themeID: String, accent: String,
    width: Double = FocusRingProfileOptions.defaultWidth
  ) {
    self.generationID = generationID
    self.themeID = themeID
    self.accent = accent
    self.width = width
  }

  /// The `--seconds` contract shared by the JankyBorders preview and the lean helper it launches.
  package static let previewSeconds: ClosedRange<Double> = 1...300
  package static let defaultPreviewSeconds: Double = 30
  package static let previewSecondsRangeMessage = "--seconds must be between 1 and 300."

  /// JankyBorders 1.9.0 centers its round stroke on the target edge. The target
  /// hides the inner half, so its native width is twice the visible thickness.
  package static func appearanceArguments(width: Double) -> [String] {
    [
      "inactive_color=0x00000000", "background_color=0x00000000", "width=\(2 * width)",
      "style=round", "hidpi=on", "ax_focus=off",
    ]
  }

  package var arguments: [String] {
    ["active_color=0xff\(accent.dropFirst())"] + Self.appearanceArguments(width: width)
  }

  /// Width follows the existing applied environment generation, not unapplied
  /// profile edits. Preview without an environment, and pre-width generations,
  /// deliberately use the default. Corrupt present state is never defaulted.
  package static func appliedWidth(root: URL) throws -> Double {
    let store = EnvironmentGenerationStore(stateRoot: root)
    guard let manifest = try store.currentManifest(),
      manifest.artifacts[FocusRingProfileOptions.artifactPath] != nil
    else { return FocusRingProfileOptions.defaultWidth }
    let data = try store.validatedArtifact(
      generationID: manifest.generationID, path: FocusRingProfileOptions.artifactPath)
    let options = try JSONDecoder().decode(FocusRingProfileOptions.self, from: data)
    guard options.width.isFinite, FocusRingProfileOptions.widthRange.contains(options.width) else {
      throw EnvironmentGenerationError.invalid(FocusRingProfileOptions.widthMessage)
    }
    return options.width
  }

  package static func read(root: URL) throws -> Self {
    let manifest = try ThemeGenerationReader(root: root).activeManifest()
    let theme = try manifest.normalizedTheme(root: root)
    return Self(
      generationID: manifest.generationID, themeID: manifest.themeID,
      accent: theme.semantic.accent.rawValue, width: try appliedWidth(root: root)
    )
  }
}
