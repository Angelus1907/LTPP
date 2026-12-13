import greenfoot.*;

/** Gusano especial: vale dos puntos. */
public class SpecialWorm extends Actor
{
    public SpecialWorm()
    {
        GreenfootImage image = new GreenfootImage(30, 15);
        image.setColor(Color.YELLOW);
        image.fillOval(0, 0, 30, 15);
        image.setColor(Color.BLACK);
        image.drawString("+2", 7, 12);
        setImage(image);
    }

    public void act()
    {
        move(1);
        if (Greenfoot.getRandomNumber(100) < 25) {
            turn(4);
        }
        if (isAtEdge()) {
            turn(180);
        }
    }
}
