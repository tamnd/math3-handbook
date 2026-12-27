---
title: "Máng trượt có thời gian cho trước"
source: content/N24-integral-equations/04-abel-radon/01-abeq-opening.md
source_hash: "7cdaedc0"
translator: agent
reviewed_by: ""
---

Một hạt cườm trượt không ma sát trên một sợi dây nằm trong một mặt phẳng thẳng đứng. Hạt xuất phát từ trạng thái đứng yên ở độ cao $h$ và cần thời gian $T(h)$ để đến mặt đất (@fig:abeq-slide). Nếu biết sợi dây, ta tính được $T$. Niels Henrik Abel đặt câu hỏi ngược lại năm 1823: ta biết thời gian $T(h)$ với mỗi độ cao, và ta tìm sợi dây.

::: figure fig:abeq-slide {fig=n24-abeq-slide width=0.72}
Một hạt cườm trên một sợi dây. Hạt đã xuất phát từ trạng thái đứng yên ở độ cao $h$ và bây giờ ở độ cao $y$. Phần vẽ đậm của sợi dây có độ dài $S(y)$.
:::

Gọi $S(y)$ là độ dài của sợi dây từ mặt đất lên đến độ cao $y$. Ta giả sử rằng độ cao luôn giảm trên đường đi xuống. Giữa hai độ cao $h$ và $y$, hạt mất thế năng $mg(h - y)$, và phần này trở thành động năng $\frac12 m v^2$ của hạt. Vậy tốc độ của hạt ở độ cao $y$ là $v = \sqrt{2g(h - y)}$. Hạt đi qua một mẩu dây có độ dài $dS = S'(y) \, dy$ trong thời gian $\frac{dS}{v}$. Tổng của các thời gian này là
$$ T(h) = \int_0^h \frac{S'(y)}{\sqrt{2g(h - y)}} \, dy . $$ {#eq:abeq-descent}
Ở đây $S'$ là hàm ẩn, và nó chỉ đứng dưới dấu tích phân. Đây là một phương trình Volterra loại một (@sec:volt-first-kind). Nhân của phương trình bằng vô cùng trên đường chéo $y = h$, vì hạt xuất phát với tốc độ 0.

Độ dài một đoạn của sợi dây ít nhất bằng hiệu của các độ cao, nên $S'(y) \ge 1$. Với $S' = 1$, hạt rơi thẳng xuống, và $T(h) = \sqrt{2h/g}$. Không có sợi dây nào nhanh hơn thế.

Với một sợi dây cho trước, tích phân này dễ tính nếu trước hết ta khử căn. Phép thế $y = h \sin^2 \psi$ trong @eq:abeq-descent cho
$$ T(h) = \sqrt{\frac{2h}{g}} \int_0^{\pi/2} S'(h \sin^2 \psi) \, \sin \psi \, d\psi . $$ {#eq:abeq-descent-sine}

::: algorithm alg:abeq-descent (Thời gian trượt xuống)
Đầu vào: một hàm `ds` trả về $S'(y)$, độ cao $h$, số $g$ và số bước $n$. Đầu ra: một xấp xỉ của $T(h)$. Chương trình lấy điểm giữa của mỗi bước trong @eq:abeq-descent-sine. Đó là hàm `DescentTime` của gói `examples/N24/abel`.

```go file=examples/N24/abel/abel.go region=descent
sum := 0.0
d := math.Pi / 2 / float64(n)
for i := 0; i < n; i++ {
    psi := (float64(i) + 0.5) * d
    sum += ds(h*math.Sin(psi)*math.Sin(psi)) * math.Sin(psi) * d
}
return math.Sqrt(2*h/g) * sum
```
:::

Ta lấy ba sợi dây với $x$ và $y$ tính bằng mét, và $g = 9.81$ mét trên giây bình phương. Đường thẳng nghiêng một góc $45^\circ$, nên $S'(y) = \sqrt2$. Parabol là $y = \frac{x^2}{8}$ với $S'(y) = \sqrt{1 + \frac2y}$. Sợi dây thứ ba là một cung của đường cycloid $x = \varphi + \sin\varphi$, $y = 1 - \cos\varphi$, tức là đường cong do một điểm trên một đường tròn lăn có bán kính 1 vẽ ra. Với đường này $S'(y) = \sqrt{\frac2y}$, như @sec:abeq-tautochrone chỉ ra. Các thời gian tính bằng giây.

| độ cao $h$ | 0.25 | 0.5 | 1 | 2 |
| --- | --- | --- | --- | --- |
| đường thẳng | 0.3193 | 0.4515 | 0.6386 | 0.9030 |
| parabol | 1.0337 | 1.0631 | 1.1186 | 1.2197 |
| cycloid | 1.0030 | 1.0030 | 1.0030 | 1.0030 |

Trên đường cycloid, thời gian không phụ thuộc vào độ cao. Một hạt xuất phát ở chỗ cao hơn phải đi quãng đường dài hơn, và hạt có đúng tốc độ mà nó cần. Christiaan Huygens tìm ra điều này bằng hình học năm 1673 [@huygens1673]. Phương pháp của Abel tìm ra điều này từ phương trình, và cho thấy rằng các đường cycloid là những sợi dây trơn duy nhất có tính chất ấy.

Phương pháp này giải @eq:abeq-descent với mọi hàm $T$ mà phương trình có nghiệm. Phương pháp dùng nhân thêm một lần nữa và đổi thứ tự của hai tích phân. Nửa sau của chương gặp lại cùng nhân ấy ở một nơi khác: khi ta biết các tích phân của một hàm trên các đường thẳng của mặt phẳng và đi tìm hàm ấy.

::: check chk:abeq-opening
1. Một hạt rơi thẳng xuống từ độ cao 1 mất bao lâu? Số nào trong bảng bằng số này, và vì sao?
2. Không có sợi dây nào ứng với thời gian $T(h) = 0.4 \sqrt h$. Vì sao?
3. Lấy đối xứng phần của một sợi dây nằm phía trên độ cao $y_0$ qua đường thẳng đứng đi qua điểm của sợi dây ở độ cao này. Thời gian $T(h)$ có thay đổi không?
:::
