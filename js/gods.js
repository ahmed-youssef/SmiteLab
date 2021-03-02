Vue.createApp({
  data() {
    return {
      godName: '',
      checkedRoles: ['Mage', 'Guardian', 'Warrior', 'Assassin', 'Hunter']
    }
  },
  computed: {
    filteredGods() {
      var filteredGods;

      filteredGods = gods.filter((god) => (god.name.toLowerCase().indexOf(this.godName.toLowerCase()) > -1));
      filteredGods = filteredGods.filter((god) => (this.checkedRoles.includes(god.role)));

      return filteredGods;
    }
  }
}).mount('#app')
