import greenfoot.*;

/** Enemigo autónomo; si toca al cangrejo, el jugador pierde. */
public class Lobster extends Actor
{
    public Lobster()
    {
        GreenfootImage image = new GreenfootImage(48, 30);
        image.setColor(new Color(160, 20, 20));
        image.fillRect(0, 5, 48, 20);
        setImage(image);
    }

    public void act()
    {
        move(3);

        if (Greenfoot.getRandomNumber(100) < 10) {
            turn(Greenfoot.getRandomNumber(91) - 45);
        }
        if (isAtEdge()) {
            turn(180);
            move(6);
        }

        Crab crab = (Crab) getOneIntersectingObject(Crab.class);
        if (crab != null) {
            getWorld().removeObject(crab);
            ((CrabWorld) getWorld()).finishGame("La langosta ha ganado");
        }
    }
}
