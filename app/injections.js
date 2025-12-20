class EditorAutomation {
    constructor() {
        this.editor = null;
        this.installed = false;
        this.mode = null;
        this.modeArgs = null;

        this.actions = {
            insertAnchor: () => {
                console.log("Action: Inserting anchor...");
                const anchors = this.editor.dom.select("a.mce-item-anchor");
                const id = "a" + (anchors.length + 1);
                
                this.editor.insertContent(
                    `<a id="${id}" contenteditable="false" class="mce-item-anchor"></a>`
                );
            },

            setHeading: (level) => {
                console.log(`Action: Setting heading to H${level}...`);
                this.editor.execCommand('FormatBlock', false, 'h' + level);
            }
        };

        this.modes = {
            anchor: () => {
                this.actions.insertAnchor();
            },

            heading: (level) => {
                this.actions.setHeading(level);
            }
        };
    }

    init() {
        if (this.installed) return;
        this.editor = window.tinymce.activeEditor;
        
        if (!this.editor) {
            console.error("ERROR: Editor not found!");
            return;
        }

        this.editor.on('click', () => {
            console.log("Click detected. Mode:", this.mode);
            if (this.mode && this.modes[this.mode]) {
                this.modes[this.mode](this.modeArgs);
            }
        });

        this.installed = true;
    }

    setMode(mode, args = null) {
        this.mode = mode;
        this.modeArgs = args;
        console.log("Mode set to:", mode, "with args:", args);
    }
}

window.EditorAutomation = new EditorAutomation();
window.EditorAutomation.init();