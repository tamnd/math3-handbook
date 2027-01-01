---
title: Al-Kashi và chu vi hình tròn
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/08-arab-kashi.md
source_hash: "0d2d80ab"
translator: agent
reviewed_by: ""
---

Chuyên luận của Jamshid al-Kashi về chu vi của hình tròn có một lời ghi cuối sách đề ngày tháng 7 năm 1424 (Mục 6.2). Nguồn của chúng tôi cho nội dung của nó là công trình nghiên cứu năm 2007 của Hogendijk. Chúng tôi chưa mở văn bản tiếng Ả Rập. Al-Kashi yêu cầu chu vi của một hình tròn bán kính 600,000 bán kính Trái Đất phải chính xác tới bề rộng của một sợi tóc [@hogendijk2007, p. 192]. Để làm điều này, ông dùng các đa giác đều có $3 \cdot 2^{28}$ cạnh.

## Nhân đôi các đa giác

Al-Kashi lấy một hình tròn bán kính 60, nên đường kính là 120. Với đa giác đều $n$ cạnh nội tiếp trong nó, gọi $k_n$ là dây cung của phần còn lại của nửa đường tròn, nên $k_n = 120 \cos(180^\circ/n)$. Khi đó $k_3 = 60$, và [@hogendijk2007, p. 193]
$$ k_{2n} = \sqrt{60\,(120 + k_n)} . $$ {#eq:arab-kashi-double}
Điều này suy ra từ $1 + \cos\theta = 2\cos^2(\theta/2)$, và đẳng thức đó cho $60(120 + k_n) = 120^2 \cos^2(90^\circ/n)$. Ông tính mỗi căn tới hai mươi vị trí trong cơ số 60, và ông viết các chữ số bằng chữ số abjad, tức là bằng các chữ cái của bảng chữ cái [@hogendijk2007, p. 193]. Cạnh của đa giác $n$ cạnh và $k_n$ là hai cạnh góc vuông của một tam giác vuông trên đường kính. Vậy chu vi trong, tức là chu vi của đa giác nội tiếp, là $n\sqrt{120^2 - k_n^2}$ [@hogendijk2007, p. 194]. Archimedes dừng lại ở 96 cạnh (@sec:arch-circle).

## Bao nhiêu cạnh là đủ

::: proposition prop:arab-kashi-error (Sai số của đa giác nội tiếp) {lean="none: two inequalities for the sine of one real number, which the text proves from the sign of a derivative"}
Với mọi số nguyên $n \ge 2$,
$$ 0 < \pi - n \sin\frac{\pi}{n} < \frac{\pi^3}{6n^2} . $$
:::

::: proof
Cho $0 < t \le \pi/2$. Hàm $t - \sin t$ có đạo hàm $1 - \cos t > 0$ trên khoảng này và bằng $0$ tại $t = 0$. Vậy $\sin t < t$ theo @prop:derivative-sign-monotone. Tiếp theo, $h(t) = \cos t - 1 + t^2/2$ có $h(0) = 0$ và $h'(t) = t - \sin t > 0$, nên $h(t) > 0$. Khi đó $g(t) = \sin t - t + t^3/6$ có $g(0) = 0$ và $g'(t) = h(t) > 0$, nên $\sin t > t - t^3/6$. Đặt $t = \pi/n$ và nhân $t - t^3/6 < \sin t < t$ với $n$.
:::

Chu vi trong ở một hình tròn bán kính 1 là $2n\sin(\pi/n)$, nên nó thiếu so với $2\pi$ một lượng nhỏ hơn $\pi^3/(3n^2)$. Với $n = 3 \cdot 2^{28} = 805{,}306{,}368$, cận này là $1.59 \cdot 10^{-17}$. Một đơn vị của vị trí thứ chín trong cơ số 60 là $60^{-9} \approx 9.92 \cdot 10^{-17}$. Chương trình Go cho $\pi - n\sin(\pi/n) = 7.968491 \cdot 10^{-18}$, và cận $\pi^3/(6n^2)$ trùng với nó ở mười sáu chữ số đầu tiên. @fig:arab-kashi cho thấy sai số sau mỗi lần nhân đôi.

::: figure fig:arab-kashi {fig=f12-arab-kashi width=0.6}
Sai số $\pi - n\sin(\pi/n)$ với $n = 6 \cdot 2^k$, $k = 0, \dots, 27$, trên một thang lôgarit, cùng với cận của @prop:arab-kashi-error. Archimedes dừng lại ở $k = 4$, và al-Kashi đi tới $k = 27$.
:::

## Kết quả

Al-Kashi tìm được các cận [@hogendijk2007, p. 195]
$$ 6;16,59,28,1,34,51,46,14,49,45 < 2\pi < 6;16,59,28,1,34,51,46,14,50,15 . $$
Lúc đầu al-Kashi tìm được 46 ở vị trí cuối của cận dưới, và ông đã sửa nó thành 45. Ông lấy $6;16,59,28,1,34,51,46,14,50$ làm giá trị, và ông đổi nó sang phân số thập phân $6.28318\,53071\,79586\,5$ [@hogendijk2007, p. 195].

Chương trình tính lại cả hai chu vi của đa giác $3 \cdot 2^{28}$ cạnh với các số 320 bit. Nó nhân đôi bắt đầu từ hình lục giác, và đây là @eq:arab-kashi-double với $c = k_n/60$.

```go file=examples/F12/arabic/arabic.go region=polygon
for i := 0; i < k; i++ {
    c = newF().Sqrt(newF().Add(two, c)) // c' = sqrt(2 + c)
    s = newF().Quo(s, c)                // s' = s/c'
    n *= 2
}
inner = newF().Mul(newF().SetInt64(n), s)
outer = newF().Quo(newF().Mul(two, inner), c) // C/I = 2/c
```

Cắt ở vị trí thứ mười, chu vi trong là $6;16,59,28,1,34,51,46,14,49,45$, và đây là cận dưới đã sửa của al-Kashi. Chu vi ngoài, tức là chu vi của đa giác ngoại tiếp, là $\dots,14,50,14$, và $50,15$ của al-Kashi là một cận trên an toàn. Bản thân giá trị $2\pi$ là $\dots,14,49,55$. Giá trị của al-Kashi lớn hơn $2\pi$ một lượng $7.92 \cdot 10^{-18}$, nhỏ hơn một phần mười của một đơn vị của vị trí thứ chín.

Một lỗi nhỏ cho thấy ông đã làm việc như thế nào. Bản chép tay ghi số cạnh bằng chữ là 800,335,168, nhưng $3 \cdot 2^{28} = 805{,}306{,}368$. Dạng cơ số 60 của nó, $1,2,8,16,12,48$, là đúng. Hogendijk đọc lỗi nhỏ này như một dấu hiệu rằng al-Kashi không quen với việc tính toán trong cơ số 10 [@hogendijk2007, p. 200].

## Một độ từ ba độ

Một bảng sin cần $\sin 1^\circ$. Giá trị $s = \sin 3^\circ$ có được từ các căn bậc hai, vì $3^\circ = 18^\circ - 15^\circ$. Theo @prop:dha-triple, $x = \sin 1^\circ$ thỏa mãn $s = 3x - 4x^3$. Đây là loại $x^3 + c = bx$ của Mục 6.6 với $b = \frac34$ và $c = s/4$. Vì $s/4 < \frac14 = 2(b/3)^{3/2}$, @thm:arab-tusi cho hai nghiệm dương, và chúng là $\sin 1^\circ$ và $\sin 59^\circ$. Hogendijk ghi chú rằng một giá trị sin trong công trình của al-Kashi không thể tính được chỉ bằng các căn bậc hai, mà là một nghiệm của một phương trình bậc ba có các hệ số tính được như thế [@hogendijk2007, p. 201, note 20]. Chúng tôi đưa ra phép lặp dưới đây như là toán học. Chúng tôi chưa mở nguồn nào gán nó cho al-Kashi, nên cuốn sách này không khẳng định như thế.

::: proposition prop:arab-kashi-iteration (Một phép lặp cho sin của một độ) {lean="none: one real map on one interval, and the text proves the bound in three lines and then applies the fixed point theorem of N1"}
Cho $s = \sin 3^\circ$ và $g(x) = (s + 4x^3)/3$. Khi đó $g$ ánh xạ $[0, 0.02]$ vào chính nó, và ở đó $|g(x) - g(y)| \le L|x - y|$ với $L = 0.0016$. Điểm bất động duy nhất của nó trong $[0, 0.02]$ là $\sin 1^\circ$. Các phần tử lặp $x_{k+1} = g(x_k)$ với $x_0 = s/3$ thỏa mãn $|x_k - \sin 1^\circ| \le L^k |x_1 - x_0|/(1 - L)$.
:::

::: proof
Vì $\sin t < t$, ta có $0 < s < \pi/60 < 0.0524$. Với $0 \le x \le 0.02$, điều này cho $0 < g(x) < (0.0524 + 0.000032)/3 < 0.02$. Ngoài ra $g(x) - g(y) = \frac43(x - y)(x^2 + xy + y^2)$, và $x^2 + xy + y^2 \le 0.0012$. Vậy $g$ là một [[contraction|ánh xạ co]] với $L = 0.0016$ (@def:contraction). Theo @thm:contraction-fixed-point, nó có một [[fixed-point|điểm bất động]] duy nhất trong $[0, 0.02]$, các phần tử lặp hội tụ tới điểm đó, và cận đó đúng. Cuối cùng $0 < \sin 1^\circ < \pi/180 < 0.02$, và $g(\sin 1^\circ) = \sin 1^\circ$ theo @eq:dha-triple. Vậy điểm bất động là $\sin 1^\circ$.
:::

Mỗi bước nhân sai số với khoảng $4\sin^2 1^\circ \approx 0.0012$, nên nó được thêm gần ba chữ số thập phân. Chương trình chạy phép lặp bằng float64 và bằng phân số chính xác.

```go file=examples/F12/arabic/arabic.go region=iteration
xs := []float64{s / 3} // x_0 = s/3
for i := 0; i < steps; i++ {
    xs = append(xs, KashiStep(s, xs[i])) // (s + 4x^3)/3
}
```

Bằng phân số chính xác, bắt đầu từ $\sin 3^\circ$ cắt ở 40 chữ số thập phân, các sai số của $x_1, \dots, x_5$ vào khoảng $-8.6 \cdot 10^{-9}$, $-1.1 \cdot 10^{-11}$, $-1.3 \cdot 10^{-14}$, $-1.6 \cdot 10^{-17}$ và $-1.9 \cdot 10^{-20}$. Vậy bốn bước cho chín vị trí trong cơ số 60. Mẫu số của $x_5$ có 9578 chữ số, nên một phép tính bằng tay phải làm tròn ở mỗi bước.

::: check chk:arab-kashi

1. Tính $k_6$ và $k_{12}$ từ $k_3 = 60$ bằng @eq:arab-kashi-double.
2. Với những $n$ nào thì @prop:arab-kashi-error bảo đảm $\pi - n\sin(\pi/n) < 10^{-6}$?
3. Viết $805{,}306{,}368$ trong cơ số 60.
:::
