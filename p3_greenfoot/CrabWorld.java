import greenfoot.*;

/** Mundo principal de la Práctica 3. */
public class CrabWorld extends World
{
    public static final int TARGET_SCORE = 10;
    private Counter counter;
    private boolean finished;

    public CrabWorld()
    {
        super(800, 600, 1);
        getBackground().setColor(new Color(50, 145, 190));
        getBackground().fill();
        prepare();
    }

    private void prepare()
    {
        counter = new Counter();
        addObject(counter, 90, 30);

        addObject(new Crab(counter), getWidth() / 2, getHeight() / 2);
        addObject(new Lobster(), 100, 100);
        addObject(new Whale(), getWidth() - 100, getHeight() - 100);

        for (int i = 0; i < 12; i++) {
            addObject(new Worm(), randomX(), randomY());
        }

        for (int i = 0; i < 3; i++) {
            addObject(new SpecialWorm(), randomX(), randomY());
        }

        showText("Flechas: girar | Objetivo: " + TARGET_SCORE + " puntos", 400, 20);
    }

    private int randomX()
    {
        return 30 + Greenfoot.getRandomNumber(getWidth() - 60);
    }

    private int randomY()
    {
        return 60 + Greenfoot.getRandomNumber(getHeight() - 90);
    }

    public void addScore(int points)
    {
        if (finished) {
            return;
        }

        counter.add(points);
        if (counter.getValue() >= TARGET_SCORE) {
            finishGame("¡Has ganado!");
        } else if (getObjects(Worm.class).isEmpty()
                && getObjects(SpecialWorm.class).isEmpty()) {
            finishGame("No quedan gusanos");
        }
    }

    public void finishGame(String message)
    {
        if (!finished) {
            finished = true;
            showText(message, getWidth() / 2, getHeight() / 2);
            Greenfoot.stop();
        }
    }
}
