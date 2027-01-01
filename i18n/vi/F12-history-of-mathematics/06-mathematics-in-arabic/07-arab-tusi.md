---
title: Có bao nhiêu nghiệm dương
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/07-arab-tusi.md
source_hash: "ed657bf6"
translator: agent
reviewed_by: ""
---

Hình vẽ của Khayyam cho $x^3 + c = bx$ chỉ ra rằng loại này có hai, một hoặc không có nghiệm dương nào. Nó không nói trường hợp nào xảy ra với $b$ và $c$ đã cho. Woepcke ghi chú rằng những nhà hình học khác viết bằng tiếng Ả Rập đã làm tốt hơn ở giới hạn này. Xuất phát từ sự kiện $(a - x)x^2$ lớn nhất tại $x = \frac23 a$, họ đã biểu diễn các giới hạn giải được của các bài toán bậc ba [@woepcke1851, pp. xvii-xviii]. Một trong các văn bản mà ông thêm vào phát biểu điều kiện chính xác $4c^3 = 27a$ cho $x^3 - cx^2 + a = 0$ [@woepcke1851, p. xviii].

## Sharaf al-Din al-Tusi

Sharaf al-Din al-Tusi đã viết về cùng các loại phương trình bậc ba. Nhan đề bài báo năm 1989 của Hogendijk, được dẫn ở Mục 6.2, gọi tên câu hỏi của mục này: số nghiệm dương của các phương trình bậc ba. Chúng tôi chưa mở bài báo đó, cũng chưa mở ấn bản năm 1986 của Rashed. Vậy mục này không khẳng định gì về các phương pháp của al-Tusi. Nó chứng minh câu trả lời cho một loại ở dạng hiện đại.

## Cận cho một lập phương và một số bằng các căn

Viết loại này là $bx - x^3 = c$. Vế trái bằng $0$ tại $x = 0$ và tại $x = \sqrt b$, và nó dương ở giữa hai điểm đó. Một nghiệm là một chỗ mà đồ thị của $bx - x^3$ gặp mức $c$. Vậy câu hỏi là đồ thị lên cao tới đâu.

::: theorem thm:arab-tusi (Các nghiệm dương của $x^3 + c = bx$) {lean="none: a statement about one real cubic, which the text proves from one factorization and the intermediate value theorem"}
Cho $b, c > 0$ và đặt $m = \sqrt{b/3}$. Phương trình $x^3 + c = bx$ có

1. hai nghiệm dương, một nghiệm trong $(0, m)$ và một nghiệm trong $(m, \sqrt b)$, nếu $c < 2m^3$;
2. nghiệm dương duy nhất $m$, một [[double-root|nghiệm kép]], nếu $c = 2m^3$;
3. không có nghiệm dương nào nếu $c > 2m^3$.
:::

::: proof
Đặt $f(x) = bx - x^3$, nên các nghiệm là các lời giải của $f(x) = c$. Vì $b = 3m^2$, ta có $f(m) = 3m^3 - m^3 = 2m^3$, và
$$ f(m) - f(x) = x^3 - 3m^2 x + 2m^3 = (x - m)^2 (x + 2m) . $$ {#eq:arab-tusi}
Với $x \ge 0$ vế phải ít nhất bằng $0$, và nó bằng $0$ chỉ tại $x = m$. Vậy $f(x) \le 2m^3$ với mọi $x \ge 0$, và dấu bằng chỉ xảy ra tại $m$. Điều này cho phần 3. Nếu $c = 2m^3$, thì $x^3 - bx + c = (x - m)^2(x + 2m)$ theo @eq:arab-tusi, nên $m$ là một nghiệm kép và là nghiệm dương duy nhất. Điều này cho phần 2.

Cho $c < 2m^3$. Với $u < v$ ta có $f(v) - f(u) = (v - u)(b - u^2 - uv - v^2)$. Nếu $0 \le u < v \le m$, thì $u^2 + uv + v^2 < 3m^2 = b$, nên $f(u) < f(v)$. Nếu $m \le u < v$, thì $u^2 + uv + v^2 > 3m^2$, nên $f(u) > f(v)$. Vậy $f$ tăng trên $[0, m]$ và giảm trên $[m, \infty)$, và trên mỗi phần nó nhận mỗi giá trị nhiều nhất một lần. Bây giờ $f(0) = 0 < c < f(m)$, và $f(\sqrt b) = 0 < c$. Theo định lý giá trị trung gian (@thm:intermediate-value), $f(x) = c$ có một nghiệm trong $(0, m)$ và một nghiệm trong $(m, \sqrt b)$. Với $x \ge \sqrt b$ ta có $f(x) \le 0 < c$. Vậy có đúng hai nghiệm dương.
:::

Đạo hàm cho cùng một bức tranh. Vì $f'(x) = b - 3x^2$ dương trên $[0, m)$ và âm sau $m$, @prop:derivative-sign-monotone chỉ ra nơi $f$ tăng và nơi nó giảm. Chứng minh ở trên không cần đạo hàm.

Ghi chú của Woepcke cho loại thứ hai của Khayyam đưa ra cùng ba trường hợp. Phương trình bậc ba $x^3 - bx + c = 0$ luôn có một nghiệm thực âm, mà nhà đại số Ả Rập không đếm. Hai nghiệm kia là ảo, hoặc dương và bằng $\sqrt{b/3}$, hoặc dương và khác nhau [@woepcke1851, p. 36]. Trong hình vẽ của Khayyam, trường hợp bằng nhau là một điểm chung duy nhất của parabol và đường hypebol với $x > 0$, theo @prop:arab-khayyam-second. Woepcke nói thêm rằng trong trường hợp này Khayyam thừa nhận một nghiệm và không phân biệt hai nghiệm bằng nhau [@woepcke1851, p. xvii].

## Một ví dụ với $b = 12$

Với $b = 12$ ta được $m = 2$ và cận $2m^3 = 16$. @fig:arab-tusi vẽ $12x - x^3$ với các mức $c = 11$, $16$ và $17$.

::: figure fig:arab-tusi {fig=f12-arab-tusi width=0.6}
Đồ thị của $12x - x^3$ với $x \ge 0$, với điểm cao nhất $(2, 16)$ của nó. Mức 11 gặp nó hai lần, mức 16 tiếp xúc với nó tại $x = 2$, và mức 17 không gặp nó.
:::

Ba phương trình này đúng như @thm:arab-tusi nói.

- $x^3 + 11 = 12x$ phân tích thành $(x - 1)(x^2 + x - 11) = 0$. Các nghiệm dương của nó là $1$ và $(-1 + \sqrt{45})/2 \approx 2.8541019662$.
- $x^3 + 16 = 12x$ phân tích thành $(x - 2)^2(x + 4) = 0$. Nghiệm dương duy nhất của nó là 2.
- $x^3 + 17 = 12x$ không có nghiệm dương nào, vì $17 > 16$.

Chương trình trong examples/F12/arabic tính cận $2(b/3)^{3/2}$, rồi xếp phương trình vào ba trường hợp của định lý.

```go file=examples/F12/arabic/arabic.go region=tusi
bound, m := TusiBound(b) // bound = 2m^3 with m = sqrt(b/3)
switch {
case math.Abs(a-bound) <= 1e-12*bound:
    return []float64{m} // the double root
case a > bound:
    return nil // no positive root
}
```

Trong chương trình, số được gọi là $a$, như trong các ghi chú của Woepcke. Trong trường hợp thứ nhất, nó tìm hai nghiệm bằng cách chia đôi các khoảng $(0, m)$ và $(m, \sqrt b)$ của chứng minh. Với $a = 11$ và $b = 12$, nó trả về 1 và 2.8541019662.

::: check chk:arab-tusi

1. Với những $c$ nào thì $x^3 + c = 27x$ có hai nghiệm dương? Nghiệm kép ở giới hạn là gì?
2. Kiểm tra @eq:arab-tusi với $m = 1$ và $x = 3$.
3. Tìm các nghiệm dương của $x^3 + 9 = 12x$. Một nghiệm là một số nguyên.
:::
