const entries_mixin = {
  data() {
    return {
      selectedEntry: null
    }
  },
  beforeMount() {
    window.addEventListener("popstate", this.entryPopStateHandler);
  },
  mounted() {
    const urlParams = new URLSearchParams(window.location.search);
    const selectedEntryName = urlParams.get('entry');
    if(selectedEntryName) {
      this.selectedEntry = this.findEntry(selectedEntryName);
    }
  },
  methods: {
    displayEntry(entry) {
      document.body.scrollTop = 0;
      document.documentElement.scrollTop = 0;
      if(!this.selectedEntry || (entry.id !== this.selectedEntry.id)) {
        history.pushState(entry, null, "?entry="+entry.name);
        this.selectedEntry = entry;
      }
    },
    displaySearch(event) {
      event.preventDefault();
      history.pushState(null, null, window.location.pathname);
      this.selectedEntry = null;
      return false;
    },
    entryPopStateHandler(event) {
      this.selectedEntry = event.state;
    },
    findEntry(name) {
      selectedEntry = null;
      for(var i = 0; i < entries.length; i++) {
        if(entries[i].name == name) {
          selectedEntry = entries[i];
          break;
        }
      }
      return selectedEntry;
    },
    findEntrybyId(id) {
      entry = null;
      for(var i = 0; i < entries.length; i++) {
        if(entries[i].id == id) {
          entry = entries[i];
          break;
        }
      }
      return entry;
    }
  }
};
