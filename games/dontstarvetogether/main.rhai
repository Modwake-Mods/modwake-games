// Mod icons ship as Klei .tex files. Convert them once to a PNG the app can show.
fn on_mod_load(folder, dir) {
    let png = dir + "/modicon.png";
    if file_exists(png) {
        return #{ icon: "modicon.png" };
    }

    let tex = dir + "/modicon.tex";
    if file_exists(tex) {
        try {
            run_tool("ktech", [tex, png]);
        } catch {
            return ();
        }
        if file_exists(png) {
            return #{ icon: "modicon.png" };
        }
    }
    ()
}
