import greenfoot.*;

/** Jugador controlado con las flechas. */
public class Crab extends Actor
{
    private final Counter counter;

    public Crab(Counter counter)
    {
        this.counter = counter;
        GreenfootImage image = new GreenfootImage(46, 34);
        image.setColor(Color.RED);
        image.fillOval(3, 5, 40, 25);
        setImage(image);
    }

    public void act()
    {
        move(4);

        if (Greenfoot.isKeyDown("left")) {
            turn(-4);
        }
        if (Greenfoot.isKeyDown("right")) {
            turn(4);
        }
        if (isAtEdge()) {
            turn(180);
            move(8);
        }

        eatSpecialWorm();
        eatWorm();
    }

    private void eatWorm()
    {
        Worm worm = (Worm) getOneIntersectingObject(Worm.class);
        if (worm != null) {
            getWorld().removeObject(worm);
            ((CrabWorld) getWorld()).addScore(1);
        }
    }

    private void eatSpecialWorm()
    {
        SpecialWorm worm = (SpecialWorm) getOneIntersectingObject(SpecialWorm.class);
        if (worm != null) {
            getWorld().removeObject(worm);
            ((CrabWorld) getWorld()).addScore(2);
        }
    }
}
