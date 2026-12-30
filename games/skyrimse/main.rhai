// Skyrim Special Edition checks that run before the game starts.
// Each check returns a list of warnings; an empty list means everything is fine.

// SKSE plugins do nothing unless the game starts through skse64_loader.exe.
fn check_skse(game) {
    let warnings = [];
    let has_plugins = dir_exists(game + "/Data/SKSE/Plugins");
    let has_loader = file_exists(game + "/skse64_loader.exe");
    if has_plugins && !has_loader {
        warnings.push("Some mods need SKSE64, which is not installed.");
    }
    warnings
}
