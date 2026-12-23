/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package pokemon.battle;

/**
 * Concrete class representing a Water-type Pokémon.
 * Damage multipliers based on the target's type:
 * - 2x against Fire
 * - 0.5x against Water and Plant
 * - 1x against Normal
 */
public class PokemonWater extends Pokemon {

    public PokemonWater(String name, int hp, int atk) {
        super(name, hp, atk);
    }

    @Override
    public void attack(PokemonNormal p) { dealDamage(p, 1.0); }

    @Override
    public void attack(PokemonFire p) { dealDamage(p, 2.0); }

    @Override
    public void attack(PokemonWater p) { dealDamage(p, 0.5); }

    @Override
    public void attack(PokemonPlant p) { dealDamage(p, 0.5); }
}
