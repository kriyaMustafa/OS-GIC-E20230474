import java.util.concurrent.Semaphore;

class FixedAccount {
    String name;
    int balance;

    FixedAccount(String name, int balance) {
        this.name = name;
        this.balance = balance;
    }
}

public class DeadlockFixed {
    static Semaphore mutex = new Semaphore(1);

    static void transfer(FixedAccount from, FixedAccount to, int amount) {
        try {
            mutex.acquire();
            try {
                Thread.sleep(100);
                from.balance -= amount;
                to.balance += amount;
                System.out.println(Thread.currentThread().getName()
                        + " transferred " + amount + " from " + from.name + " to " + to.name);
            } finally {
                mutex.release();
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    public static void main(String[] args) throws InterruptedException {
        FixedAccount accountA = new FixedAccount("A", 1000);
        FixedAccount accountB = new FixedAccount("B", 1000);

        int startingTotal = accountA.balance + accountB.balance;
        System.out.println("Starting total: " + startingTotal
                + " (A=" + accountA.balance + ", B=" + accountB.balance + ")");

        Thread t1 = new Thread(() ->
                transfer(accountA, accountB, 100),
                "Worker 1"
        );

        Thread t2 = new Thread(() ->
                transfer(accountB, accountA, 200),
                "Worker 2"
        );

        t1.start();
        t2.start();

        t1.join();
        t2.join();

        int finalTotal = accountA.balance + accountB.balance;
        System.out.println("Final A: " + accountA.balance);
        System.out.println("Final B: " + accountB.balance);
        System.out.println("Final total: " + finalTotal);
        System.out.println("No deadlock occurred");
    }
}
