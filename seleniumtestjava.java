package ex1;

import org.junit.Test;
import org.junit.Assert;
import org.openqa.selenium.Alert;
import org.openqa.selenium.By;

public class AlertBox extends BaseTestJUNIT {

    @Test
    public void handleTextboxAlert() throws InterruptedException {
        driver.findElement(By.xpath("//a[@href='#Textbox' and contains(@class,'analystic')]")).click();
        driver.findElement(By.xpath("//button[contains(text(),'demonstrate the prompt box')]")).click();

        Alert alert = driver.switchTo().alert();
        String alertText = alert.getText();
        Assert.assertEquals("Alert text mismatch!", "Please enter your name", alertText);

        String name = "Anshuman";
        alert.sendKeys(name);
        alert.accept();

        String output = driver.findElement(By.id("demo1")).getText();
        Assert.assertTrue("Name not found in output!", output.contains(name));

        System.out.println("Prompt alert success");
    }
}