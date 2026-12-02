public class Length {
    static int myLength(String text) {
        int count = 0;
        for (char c : text.toCharArray()) {
            count++;
        }
        return count;
    }

    public static void main(String[] args) {
        System.out.println(myLength("The lord is good."));
    }
}
