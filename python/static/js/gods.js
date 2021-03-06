const app = Vue.createApp({
  data() {
    return {
      godName: '',
      checkedRoles: ['Mage', 'Guardian', 'Warrior', 'Assassin', 'Hunter'],
      selectedGod: null
    }
  },
  beforeMount() {
    window.addEventListener("popstate", this.godPopStateHandler);
  },
  mounted() {
    const urlParams = new URLSearchParams(window.location.search);
    const selectedGodName = urlParams.get('god');
    if(selectedGodName) {
      this.selectedGod = this.findGod(selectedGodName);
    }
  },
  computed: {
    filteredGods() {
      var filteredGods;

      filteredGods = gods.filter((god) =>
        (god.name.toLowerCase().indexOf(this.godName.toLowerCase()) > -1));
      filteredGods = filteredGods.filter((god) =>
        (this.checkedRoles.includes(god.role)));

      return filteredGods;
    }
  },
  methods: {
    displayGod(god) {
      history.pushState(god, null, "?god="+god.name);
      this.selectedGod = god;
    },
    godPopStateHandler(event) {
      this.selectedGod = event.state;
    },
    findGod(godName) {
      selectedGod = null;
      for(var i = 0; i < gods.length; i++) {
        if(gods[i].name == godName) {
          selectedGod = gods[i];
          break;
        }
      }
      return selectedGod;
    }
  }
});
const vm = app.mount('#app')

function displaySearch(event) {
  event.preventDefault();
  history.pushState(null, null, window.location.pathname);
  vm.selectedGod = null
  return false;
}
