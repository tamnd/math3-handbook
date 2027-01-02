---
title: Fibonacci và Flos
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/02-rena-fibonacci.md
source_hash: "c71eaa4c"
translator: agent
reviewed_by: ""
---

Trong ấn bản của Boncompagni, cuốn sách về tính toán của Fibonacci bắt đầu bằng những chữ “Incipit liber Abaci Compositus a leonardo filio Bonacij Pisano In Anno. Mº ccº ij.º” [@boncompagni1857, p. 1]. Bằng tiếng Việt: đây là phần mở đầu của cuốn sách về bàn tính, do Leonardo, con trai của Bonaccio, người Pisa, soạn vào năm 1202. Cũng những dòng đó gửi cuốn sách tới “magister Michael Scotte”, thầy Michael Scot. Chương 6 đã đưa ra hai năm 1202 và 1228 của cuốn sách qua Karpinski (@sec:arab-latin).

## Những con thỏ

Bài toán nổi tiếng nhất của Liber abaci có tiêu đề “Quot paria coniculorum in uno anno ex uno pario germinentur” [@boncompagni1857, p. 283]. Bài toán hỏi một cặp thỏ sinh ra bao nhiêu cặp trong một năm. Một người đặt một cặp thỏ vào một chỗ có tường ở mọi phía. Bản in cho quy luật sinh sôi: “cum natura eorum sit per singulum mensem aliud par germinare”. Bản tính của chúng là mỗi tháng sinh ra một cặp khác. Và “in secundo mense ab eorum natiuitate germinant”: chúng sinh con trong tháng thứ hai sau khi chúng ra đời.

Fibonacci đếm từng tháng một. Cặp đầu tiên sinh con ngay, nên sau tháng thứ nhất có 2 cặp. Sau tháng thứ hai có 3 cặp, vì chỉ cặp đầu tiên sinh con. Sau tháng thứ ba có 5 cặp. Ông kết thúc: “in ultimo mense, erunt paria 377”, trong tháng cuối cùng sẽ có 377 cặp [@boncompagni1857, p. 284]. Một bảng ở lề liệt kê các số đếm, và văn bản cộng mỗi số đếm với số đứng sau nó. Mười hai số đếm là 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233 và 377. Mỗi số đếm là tổng của hai số đứng trước nó. Các cặp ở cuối một tháng là các cặp của tháng trước, cùng với một cặp mới cho mỗi cặp đã sống từ hai tháng trước. Hàm Rabbits trong examples/F12/cubic cho ra cùng mười hai số đó.

## Flos và phương trình bậc ba của nó

Flos là một tác phẩm ngắn hơn. Dòng đầu tiên của nó trong tập thứ hai của Boncompagni là “Incipit flos Leonardi bigolli pisani super solutionibus quarumdam questionum ad numerum et ad geometriam” [@boncompagni1862, p. 227]. Bằng tiếng Việt: bông hoa của Leonardo Bigollo người Pisa, về lời giải của một số câu hỏi về số và về hình học. Ông viết gửi “gloriosissime princeps Frederice”, hoàng thân Frederick vinh quang nhất. Thầy John xứ Palermo, “phylosophus uester”, nhà triết học của hoàng thân, đã cùng ông bàn nhiều câu hỏi về số ở Pisa. Một câu hỏi đòi “vt inueniretur quidam cubus numerus, qui cum suis duobus quadratis et decem radicibus in unum collectis essent uiginti” [@boncompagni1862, p. 228]. Câu hỏi này đòi tìm một lập phương mà cùng với hai bình phương của nó và mười căn của nó thì thành hai mươi. Theo cách nói hiện đại,
$$ x^3 + 2x^2 + 10x = 20 . $$ {#eq:rena-flos}
Flos không ghi niên đại trên những trang mà chúng tôi đã mở.

Sau đó Fibonacci so sánh nghiệm với các đường vô tỉ trong Quyển X của Euclid (@sec:eucl-incommensurable). Ông xét lần lượt từng đường và thấy rằng “nullum ipsorum congruere posse uni ex .x. radicibus supradictis”, không đường nào trong số đó có thể là nghiệm [@boncompagni1862, p. 228]. Về sau ông tóm tắt: “linea ab., ut demonstratum est, non est aliqua ex quindecim lineis, de quibus fit mentio in .xº euclidis” [@boncompagni1862, p. 234]. Đường $ab$, như ông đã chứng minh, không phải là đường nào trong mười lăm đường mà Quyển X nói tới.

Theo cách nói hiện đại, mỗi đường của Quyển X được làm từ một đường hữu tỉ bằng thước kẻ và compa. Euclid làm ra nó như cạnh của một hình vuông có diện tích cho trước. Vậy dạng hiện đại của khẳng định là: nghiệm không dựng được. Chúng ta chứng minh điều này từ @thm:rcc-wantzel, định lý nói rằng một số dựng được có bậc trên $\mathbb{Q}$ là một lũy thừa của 2.

::: proposition prop:rena-flos (Khẳng định của Fibonacci dưới dạng hiện đại) {lean="none: a statement about one cubic, proved here from the rational root theorem and the degree of a constructible number"}
Cho $f(x) = x^3 + 2x^2 + 10x - 20$. Khi đó:

1. $f$ có đúng một nghiệm thực $\alpha$, và $1 < \alpha < 2$;
2. $f$ không có nghiệm hữu tỉ, và $f$ bất khả quy trên $\mathbb{Q}$;
3. $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 3$, nên $\alpha$ không phải là một số dựng được, và $\alpha$ không nằm trong trường $K_n$ nào của một tháp $\mathbb{Q} = K_0 \subset K_1 \subset \dots \subset K_n$ với $[K_{i} : K_{i-1}] = 2$ cho mỗi $i$.
:::

::: proof
Kế hoạch là chỉ ra rằng $f$ tăng, sau đó thử các ứng viên hữu tỉ, và cuối cùng so sánh các bậc.

Với phần 1, đạo hàm là $f^{\prime}(x) = 3x^2 + 4x + 10$. Biệt thức của nó là $16 - 120 < 0$, và hệ số cao nhất của nó dương, nên $f^{\prime}(x) > 0$ với mọi $x$ thực. Vậy $f$ tăng ngặt và có nhiều nhất một nghiệm thực. Bây giờ $f(1) = -7 < 0$ và $f(2) = 16 > 0$. Theo định lý giá trị trung gian (@thm:intermediate-value), $f$ có một nghiệm $\alpha$ với $1 < \alpha < 2$.

Với phần 2, cho $r$ là một nghiệm hữu tỉ. Theo @thm:rrt-rational-root, $r$ là một số nguyên chia hết 20. Nghiệm thực duy nhất nằm ngặt giữa 1 và 2, và không có số nguyên nào nằm ở đó. Vậy $f$ không có nghiệm hữu tỉ. Nếu $f$ là tích của hai đa thức có bậc dương với hệ số hữu tỉ, thì một trong hai đa thức đó có bậc 1, và $f$ sẽ có một nghiệm hữu tỉ. Vậy $f$ bất khả quy trên $\mathbb{Q}$.

Với phần 3, $f$ là đa thức monic, bất khả quy và có $\alpha$ là một nghiệm, nên nó là đa thức tối tiểu của $\alpha$, và $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 3$. Theo @thm:rcc-wantzel, bậc của một số dựng được là một lũy thừa của 2, và 3 không phải là một lũy thừa như vậy. Vậy $\alpha$ không dựng được. Nếu $\alpha$ nằm trong $K_n$, thì $\mathbb{Q}(\alpha) \subset K_n$, và công thức tháp sẽ cho rằng $3$ chia hết $[K_n : \mathbb{Q}] = 2^n$. Điều này sai.
:::

Theo @thm:rcc-tower, các tháp trong phần 3 cho đúng các số dựng được. Vậy phần 3 nói cùng một điều hai lần, một lần cho thước kẻ và compa và một lần cho căn bậc hai.

*Phát biểu lại mất đi những gì.* Fibonacci so sánh nghiệm với mười lăm loại đường có tên, từng loại một, như một nhà hình học của Quyển X sẽ làm. Ông không nói về trường, về bậc hay về mọi phép dựng. Dạng hiện đại chứng minh nhiều hơn điều ông khẳng định. Nó cũng dựa trên cách đọc rằng mọi đường của Quyển X đều dựng được, và đó là một phát biểu về Euclid chứ không phải một định lý có nghĩa cố định.

## Nghiệm của Fibonacci

Vì không có đường chính xác nào của Euclid khớp, Fibonacci chuyển sang một giá trị gần đúng: “studui solutionem eius ad propinquitatem reducere”, tôi đã cố đưa lời giải của nó tới gần [@boncompagni1862, p. 234]. Ông tìm thấy nghiệm “esse unum et minuta .xxii. et secunda .vii. et tertia .xlii. et quarta .xxxiii. et quinta .iiii. et sexta .xl.”. Đó là một, 22 phút, 7 giây, 42 phần thứ ba, 33 phần thứ tư, 4 phần thứ năm và 40 phần thứ sáu. Trong ký hiệu của Chương 2 (@def:meso-sexagesimal) nó là
$$ 1;22,7,42,33,4,40 = 1 + \frac{22}{60} + \frac{7}{60^2} + \frac{42}{60^3} + \frac{33}{60^4} + \frac{4}{60^5} + \frac{40}{60^6} . $$ {#eq:rena-fib-root}
Trang sách không nói ông đã tìm ra các chữ số này như thế nào, và chúng tôi không đoán.

Chúng ta có thể kiểm tra nghiệm bằng các công cụ của @sec:rena-cardano. Phép tịnh tiến $x = y - \frac23$ khử số hạng chứa $x^2$ (@prop:rrt-depress). Chương trình làm việc đó với các phân số chính xác.

```go file=examples/F12/cubic/cubic.go region=depress
s := new(big.Rat).Quo(a, big.NewRat(3, 1)) // s = a/3, and x = y - s
s2 := new(big.Rat).Mul(s, s)
p = new(big.Rat).Sub(b, new(big.Rat).Mul(big.NewRat(3, 1), s2)) // p = b - 3s^2
q = new(big.Rat).Mul(big.NewRat(2, 1), new(big.Rat).Mul(s2, s)) // 2s^3
q.Sub(q, new(big.Rat).Mul(b, s))                                // - bs
q.Add(q, c)                                                     // + c
return p, q
```

Với $a = 2$, $b = 10$ và $c = -20$, chương trình trả về $p = \frac{26}3$ và $q = -\frac{704}{27}$. Vậy @eq:rena-flos trở thành
$$ y^3 + \frac{26}{3}\,y = \frac{704}{27}, \qquad \left(\frac{352}{27}\right)^2 + \left(\frac{26}{9}\right)^3 = \frac{5240}{27} . $$ {#eq:rena-flos-depressed}
Đây là lập phương và các vật bằng một số, loại của @eq:rena-six-twenty, và số nằm dưới căn bậc hai trong quy tắc là dương. Quy tắc của @thm:rena-cardano cho
$$ y = \sqrt[3]{\sqrt{5240/27} + 352/27} - \sqrt[3]{\sqrt{5240/27} - 352/27} = 2.0354747745 , $$
và $\alpha = y - \frac23 = 1.3688081078214$. Mười hai bước của phương pháp Newton bắt đầu từ $x = 1$ cho cùng các chữ số đó. Viết bằng các chữ số cơ số 60, nghiệm là $\alpha = 1;22,7,42,33,4,38,30, \dots$. Vậy năm chữ số đầu của Fibonacci là đúng, và chữ số thứ sáu của ông là 40, trong khi chữ số đúng là 38. Như một số, @eq:rena-fib-root trừ $\alpha$ bằng $3.2 \cdot 10^{-11}$. Con số này vào khoảng một đơn vị rưỡi của chữ số thứ sáu, vì $60^{-6} = 2.1 \cdot 10^{-11}$.

::: check chk:rena-fibonacci

1. Tiếp tục các số đếm của những con thỏ thêm hai tháng nữa.
2. Tính $f(1.3688)$ và $f(1.3689)$ với đa thức của @prop:rena-flos, và nói giá trị nào âm.
3. Vì sao phần 2 của @prop:rena-flos chỉ cần các ứng viên là số nguyên?
:::
