import greenfoot.*;

/** Gusano normal: se mueve lentamente en horizontal. */
public class Worm extends Actor
{
    public Worm()
    {
        GreenfootImage image = new GreenfootImage(26, 12);
        image.setColor(new Color(245, 220, 100));
        image.fillOval(0, 0, 26, 12);
        setImage(image);
    }

    public void act()
    {
        move(1);
        if (isAtEdge()) {
            turn(180);
        }
    }
}
