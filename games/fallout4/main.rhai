// Fallout 4 checks that run before the game starts.
// Each check returns a list of warnings; an empty list means everything is fine.

// F4SE plugins do nothing unless the game starts through f4se_loader.exe.
fn check_f4se(game) {
    let warnings = [];
    let has_plugins = dir_exists(game + "/Data/F4SE/Plugins");
    let has_loader = file_exists(game + "/f4se_loader.exe");
    if has_plugins && !has_loader {
        warnings.push("Some mods need F4SE (Data/F4SE/Plugins exists) but f4se_loader.exe is not installed. Install F4SE or those mods will not work.");
    }
    warnings
}
