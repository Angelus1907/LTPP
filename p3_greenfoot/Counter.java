import greenfoot.*;

/** Contador visible y encapsulado. */
public class Counter extends Actor
{
    private int value;

    public Counter()
    {
        updateImage();
    }

    public void add(int amount)
    {
        value += amount;
        updateImage();
    }

    public int getValue()
    {
        return value;
    }

    private void updateImage()
    {
        setImage(new GreenfootImage("Puntos: " + value, 26, Color.WHITE,
                                    new Color(0, 0, 0, 160)));
    }
}
