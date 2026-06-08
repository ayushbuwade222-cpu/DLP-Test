class UserService {

    constructor() {
        this.users = [];
    }

    addUser(user) {
        this.users.push(user);
    }

    getUsers() {
        return this.users;
    }
}

const service = new UserService();

for(let i = 0; i < 100; i++) {
    service.addUser({
        id: i,
        name: `User_${i}`
    });
}

console.log(service.getUsers());