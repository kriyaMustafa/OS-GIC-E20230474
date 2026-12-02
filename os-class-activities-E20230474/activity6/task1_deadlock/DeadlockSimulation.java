import java.util.concurrent.Semaphore;

class Account {
    String name;
    int balance;
    Semaphore lock = new Semaphore(1);

    Account(String name, int balance) {
        this.name = name;
        this.balance = balance;
    }
}

class Transfer {
    static void transfer(Account from, Account to, int amount) {
        try {
            System.out.println(Thread.currentThread().getName()
                    + " trying to lock FROM " + from.name);
            from.lock.acquire();
            System.out.println(Thread.currentThread().getName()
                    + " locked FROM " + from.name);

            Thread.sleep(100);

            System.out.println(Thread.currentThread().getName()
                    + " trying to lock TO " + to.name + " (holding " + from.name + ")");
            to.lock.acquire();
            System.out.println(Thread.currentThread().getName()
                    + " locked TO " + to.name);

            from.balance -= amount;
            to.balance += amount;

            System.out.println(Thread.currentThread().getName()
                    + " transferred " + amount + " from " + from.name + " to " + to.name);

            to.lock.release();
            from.lock.release();
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}

public class DeadlockSimulation {
    public static void main(String[] args) throws InterruptedException {
        Account accountA = new Account("Account A", 1000);
        Account accountB = new Account("Account B", 1000);

        System.out.println("Starting balances: Account A = " + accountA.balance
                + ", Account B = " + accountB.balance
                + " (Total = " + (accountA.balance + accountB.balance) + ")");

        Thread t1 = new Thread(() ->
                Transfer.transfer(accountA, accountB, 100),
                "Worker 1"
        );

        Thread t2 = new Thread(() ->
                Transfer.transfer(accountB, accountA, 200),
                "Worker 2"
        );

        t1.start();
        t2.start();

        /* Watchdog timeout: wait up to 2 seconds for both workers */
        t1.join(2000);
        t2.join(2000);

        if (t1.isAlive() && t2.isAlive()) {
            System.out.println("\nDeadlock detected: transactions are stuck");
            System.out.println("Worker 1 holds Account A and is waiting for Account B");
            System.out.println("Worker 2 holds Account B and is waiting for Account A");
            System.out.println("Final balances: Account A = " + accountA.balance
                    + ", Account B = " + accountB.balance);
            System.exit(0);
        }

        System.out.println("Final balances: Account A = " + accountA.balance
                + ", Account B = " + accountB.balance);
    }
}
