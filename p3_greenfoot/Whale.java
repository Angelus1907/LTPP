import greenfoot.*;

/** Tercer jugador: persigue actores y aumenta de tamaño al comer. */
public class Whale extends Actor
{
    private int scale = 45;

    public Whale()
    {
        updateImage();
    }

    public void act()
    {
        move(2);
        if (Greenfoot.getRandomNumber(100) < 5) {
            turn(Greenfoot.getRandomNumber(61) - 30);
        }
        if (isAtEdge()) {
            turn(180);
        }

        Crab crab = (Crab) getOneIntersectingObject(Crab.class);
        if (crab != null) {
            getWorld().removeObject(crab);
            ((CrabWorld) getWorld()).finishGame("La ballena ha ganado");
            return;
        }

        Lobster lobster = (Lobster) getOneIntersectingObject(Lobster.class);
        if (lobster != null) {
            getWorld().removeObject(lobster);
            grow();
        }

        Worm worm = (Worm) getOneIntersectingObject(Worm.class);
        if (worm != null) {
            getWorld().removeObject(worm);
            grow();
        }
    }

    private void grow()
    {
        scale += 3;
        updateImage();
    }

    private void updateImage()
    {
        GreenfootImage image = new GreenfootImage(scale, Math.max(22, scale / 2));
        image.setColor(new Color(50, 60, 120));
        image.fillOval(0, 0, image.getWidth(), image.getHeight());
        setImage(image);
    }
}
