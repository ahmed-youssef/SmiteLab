const app = Vue.createApp({
  data() {
    return {
      godName: '',
      godLevel: 20,
      selectedGod: null,
    }
  },
  computed: {
    filteredGods() {
      var filtered = [];

      if(this.selectedGod) {
        return [];
      }

      this.filter_by_name(entries, this.godName, filtered);
      return filtered;
    }
  },
  methods: {
    filter_by_name(entries, name, filtered) {
      var i = 0;

      if(name.length < 2) {
        return;
      }

      for(god of entries) {
        if(i >= 5) {
          break;
        }
        if(this.name_match(god.name)) {
          filtered.push(god);
          i++;
        }
      }
    },
    name_match(entry_name) {
      return (entry_name.toLowerCase().indexOf(this.godName.toLowerCase()) > -1);
    },
    god_selected(god) {
      this.godName = god.name;
      this.selectedGod = god;
    }
  }
});
const vm = app.mount('#app')
