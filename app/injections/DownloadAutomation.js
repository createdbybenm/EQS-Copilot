class DownloadAutomation {
    constructor() {
        this.btn = null;
        this._clickHandler = null;
        this.startClicked = false;
    }

    init() {
        this.destroy();
        this._clickHandler = () => {
                console.log("✅ Start button clicked.");
                this.startClicked = true;
        };
        this.btn = document.querySelector(".task-details app-task-status-actions a");
        console.log("DownloadAutomation button:", this.btn);
        if (this.btn) {
            this.btn.addEventListener("click", this._clickHandler);
        }
        console.log("✅DownloadAutomation initialized on this tab.");
    }

    wasClicked() {
        return this.startClicked;
    }

    destroy() {
        if (this.btn != null && this._clickHandler != null) {
            this.btn.removeEventListener("click", this._clickHandler);
        }
        this.btn = null;
        this._clickHandler = null;
        console.log("DownloadAutomation destroyed.");
    }
}
window.DownloadAutomation = new DownloadAutomation();