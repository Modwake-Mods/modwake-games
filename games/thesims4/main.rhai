// Checks that run before the game starts.
// Each returns a list of warnings; an empty list means everything is fine.

fn check_mods(game) {
    let warnings = [];
    let user = folder("user");
    let options = user + "/Options.ini";
    if file_exists(options) {
        let text = read_text(options);
        if text.contains("modsdisabled = 1") {
            warnings.push("Mods are turned off in the game's options.");
        }
        if text.contains("scriptmodsenabled = 0") {
            warnings.push("Script mods are turned off in the game's options.");
        }
    }
    let config = user + "/Mods/Resource.cfg";
    if file_exists(config) && !read_text(config).contains("*/*.package") {
        warnings.push("Resource.cfg does not load mods from subfolders. Delete it and Modwake will write a new one.");
    }
    warnings
}
