const app = Vue.createApp({
  mixins: [entries_mixin],
  data() {
    return {
      godName: '',
      checkedRoles: ['Mage', 'Guardian', 'Warrior', 'Assassin', 'Hunter'],
    }
  },
  computed: {
    filteredEntries() {
      var filteredGods;

      filteredGods = entries.filter((god) =>
        (god.name.toLowerCase().indexOf(this.godName.toLowerCase()) > -1));
      filteredGods = filteredGods.filter((god) =>
        (this.checkedRoles.includes(god.role)));

      return filteredGods;
    }
  }
});
const vm = app.mount('#app')
