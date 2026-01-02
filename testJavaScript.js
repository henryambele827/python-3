class User {
  #name;
  constructor(name, email, password) {
    this.#name = name;
    this.email = email;
    this.password = password;
  }

  getUser() {
    console.log("bool");
    return this;
  }
}

const user = new User("henry", "henryambele827@gmail.com", 1590);

console.log(typeof user);

const { password, email } = user;
console.log(password, email);
