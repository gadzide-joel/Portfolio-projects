/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package pokemon.battle;

/**
 * The abstract base class for all Pokémon types.
 * It defines common attributes and abstract methods for combat.
 */
public abstract class Pokemon {

    // Protected members allow subclasses to access them directly
    protected String name; 
    protected int hp; // Health Points (Points de Vie)
    protected int atk; // Attack Power (Force d'Attaque)

    public Pokemon(String name, int hp, int atk) {
        this.name = name;
        this.hp = hp;
        this.atk = atk;
    }

    // --- Getters (Accessors) ---

    public String getName(){
        return name;
    }
    
    public int getHp() {
        return hp;
    }

    public int getAtk() {
        return atk;
    }
    
    // --- Utility Methods ---
    
    /**
     * Checks if the Pokémon is defeated (HP reached 0).
     * @return true if HP is 0 or less, false otherwise.
     */
    public boolean isDead(){
        return hp <= 0;
    }

    /**
     * Applies a type-adjusted attack to a target and logs the outcome.
     * Shared by every subclass so the KO checks, HP clamping and battle log
     * are written once instead of sixteen times.
     * @param target the Pokémon being attacked
     * @param multiplier the type effectiveness factor (2.0, 1.0 or 0.5)
     */
    protected void dealDamage(Pokemon target, double multiplier) {
        if (isDead()) {
            System.out.println(getName() + " is KO and cannot attack!");
            return;
        }
        if (target.isDead()) {
            System.out.println(target.getName() + " is already KO, the attack has no effect!");
            return;
        }

        int damage = (int) (atk * multiplier);
        target.hp = Math.max(0, target.hp - damage);

        System.out.println(name + " (" + getClass().getSimpleName() + ") attacks "
                + target.getName() + " (" + target.getClass().getSimpleName() + ") and deals "
                + damage + " damage!");
    }
    
    /**
     * Displays the current status of the Pokémon to the console.
     */
    public void display(){
        
        System.out.println(" Pokémon Name: " + this.name  + ";" + " Health Points: " + this.hp + ";" + " Attack Power: " + this.atk +";" + " Type: " + this.getClass().getSimpleName() + ", " + "Is it KO? : " + this.isDead());
        System.out.println("  Life status of " + this.name + " : " + (isDead() ? "KO" : "Alive"));
        
    }
   
    // --- Abstract Attack Methods (Polymorphism via Method Overloading) ---
    // Subclasses MUST implement all these specific attack methods.
    public abstract void attack(PokemonNormal p);
    public abstract void attack(PokemonFire p);
    public abstract void attack(PokemonWater p);
    public abstract void attack(PokemonPlant p);
    

}
