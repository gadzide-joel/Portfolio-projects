/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package pokemon.battle;

/**
 * Concrete class representing a Normal-type Pokémon.
 * Normal-type attacks have no specific damage multiplier against other types
 * in this simplified implementation.
 */
public class PokemonNormal extends Pokemon {

    public PokemonNormal(String name, int hp, int atk) {
        super(name, hp, atk);
    }

    // Neutral damage (1.0x) against every target type.
    @Override
    public void attack(PokemonNormal p) { dealDamage(p, 1.0); }

    @Override
    public void attack(PokemonFire p) { dealDamage(p, 1.0); }

    @Override
    public void attack(PokemonWater p) { dealDamage(p, 1.0); }

    @Override
    public void attack(PokemonPlant p) { dealDamage(p, 1.0); }
}
