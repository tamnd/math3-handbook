---
title: Xác suất đều trên một khoảng
source: content/P1-probability/01-probability-spaces/07-ps-uniform-interval.md
source_hash: "233d3690"
translator: agent
reviewed_by: ""
---

Một vòng quay có kim chỉ dừng tại một điểm $x$ của một đường tròn có độ dài 1, mà ta cắt ra và duỗi thành khoảng $[0, 1)$. Không có điểm nào được ưu tiên. Khả năng kim dừng trong $[0.2, 0.5]$ là bao nhiêu? Câu trả lời tự nhiên là độ dài $0.3$ của khoảng đó. Tương tự, khả năng kim dừng trong một hợp các khoảng tách rời nhau phải bằng tổng độ dài của chúng, như ở @fig:ps-interval-lengths. Mục này biến các câu trả lời đó thành một không gian xác suất.

::: figure fig:ps-interval-lengths {fig=p1-interval-lengths width=1.0}
Với một điểm đều trong $[0, 1]$, biến cố $[0.1, 0.3] \cup [0.55, 0.6] \cup [0.8, 0.95]$ có xác suất $0.2 + 0.05 + 0.15 = 0.4$, bằng tổng độ dài của ba khoảng.
:::

## Định nghĩa và định lý tồn tại

Ta lấy $\Omega = [0, 1]$ và σ-đại số $\mathcal{B}([0, 1])$ của các tập Borel, tức là σ-đại số sinh bởi các khoảng con của $[0, 1]$, như ở @sec:ps-axioms.

::: definition def:uniform-interval (Xác suất đều trên một khoảng)
**Xác suất đều** trên $[0, 1]$ là một độ đo xác suất $\mathbb{P}$ trên $([0, 1], \mathcal{B}([0, 1]))$ sao cho
$$ \mathbb{P}([c, d]) = d - c \quad \text{với mọi } 0 \le c \le d \le 1 . $$
Một điểm $\omega$ được chọn theo xác suất này gọi là một điểm đều trong $[0, 1]$.
:::

::: lean def:uniform-interval
:::

Định nghĩa đòi hỏi một thứ mà ta chưa xây dựng. Nó chỉ ấn định các giá trị trên các khoảng, trong khi một tập Borel có thể phức tạp hơn nhiều so với một hợp các khoảng. Một độ đo như vậy có tồn tại không, và nó có duy nhất không? Cả hai câu trả lời đều là có.

::: theorem thm:uniform-interval-exists (Sự tồn tại của xác suất đều)
Có đúng một độ đo xác suất $\mathbb{P}$ trên $([0, 1], \mathcal{B}([0, 1]))$ với $\mathbb{P}([c, d]) = d - c$ với mọi $0 \le c \le d \le 1$.
:::

::: lean thm:uniform-interval-exists
:::

Ta không chứng minh định lý này ở đây. Chứng minh cần các công cụ của lý thuyết độ đo, và học phần giải tích N6 trình bày đầy đủ. Chứng minh xây dựng độ dài của một tập từ các phủ gồm đếm được khoảng, và chỉ ra rằng độ dài này cộng tính đếm được trên các tập Borel. Ý tưởng này có từ Henri Lebesgue, năm 1902 [@lebesgue1902]. Trong cuốn sách này, ta dùng định lý như một sự kiện đã biết, như nhiều sách xác suất vẫn làm trong các chương đầu [@billingsley1995; @grimmett2020].

Điều tương tự đúng cho mọi khoảng $[a, b]$ với $a < b$: xác suất đều trên $[a, b]$ gán cho khoảng $[c, d] \subseteq [a, b]$ xác suất $(d - c)/(b - a)$. Trong mặt phẳng, xác suất đều trên hình vuông đơn vị gán cho mỗi hình chữ nhật diện tích của nó, và đó là mô hình phi tiêu của @sec:ps-beyond-finite.

## Các hệ quả

Mọi quy tắc của @sec:ps-rules và @sec:ps-continuity đều đúng cho xác suất đều, vì nó là một độ đo xác suất. Các quy tắc đó cho ta giá trị trên nhiều tập không phải là khoảng.

::: proposition prop:ps-uniform-consequences (Điểm và tập đếm được)
Cho $\mathbb{P}$ là xác suất đều trên $[0, 1]$.

1. $\mathbb{P}(\{x\}) = 0$ với mỗi $x \in [0, 1]$.
2. Với $0 \le c \le d \le 1$, các khoảng $(c, d)$, $[c, d)$, $(c, d]$ và $[c, d]$ đều có xác suất $d - c$.
3. Mỗi tập đếm được $C \subseteq [0, 1]$ có $\mathbb{P}(C) = 0$. Nói riêng, $\mathbb{P}(\mathbb{Q} \cap [0, 1]) = 0$.
4. Xác suất của một hợp hữu hạn hay đếm được các khoảng đôi một rời nhau bằng tổng độ dài của chúng.
:::

::: proof
1. $\{x\} = [x, x]$, nên $\mathbb{P}(\{x\}) = x - x = 0$.
2. Chẳng hạn, với $c < d$ ta có $[c, d] = (c, d) \cup \{c\} \cup \{d\}$, một hợp rời nhau. Theo phần 1 và tính cộng tính hữu hạn, $\mathbb{P}((c, d)) = \mathbb{P}([c, d]) = d - c$. Các khoảng nửa mở được xử lý tương tự.
3. Liệt kê $C = \{x_1, x_2, \ldots\}$ không lặp lại. Khi đó $C$ là hợp rời nhau của các tập $\{x_k\}$, và tính cộng tính đếm được cho $\mathbb{P}(C) = \sum_k 0 = 0$. Các số hữu tỉ trong $[0, 1]$ tạo thành một tập đếm được.
4. Đây chính là tính cộng tính đếm được, với các giá trị của phần 2.
:::

::: lean prop:ps-uniform-consequences
:::

Thoạt nhìn, phần 3 gây ngạc nhiên. Các số hữu tỉ có mặt ở khắp nơi trong $[0, 1]$: mỗi khoảng, dù ngắn đến đâu, cũng chứa một số hữu tỉ. Vậy mà một điểm đều là số hữu tỉ với xác suất 0. Các số vô tỉ có xác suất 1.

::: example ex:ps-decimal-digits (Các chữ số thập phân)
Viết một điểm đều $\omega$ trong $[0, 1)$ dưới dạng thập phân, $\omega = 0.d_1 d_2 d_3 \ldots$. Biến cố “$d_1 = 7$” là khoảng $[0.7, 0.8)$, có xác suất $0.1$. Biến cố “$d_1 = 7$ và $d_2 = 3$” là $[0.73, 0.74)$, có xác suất $0.01$. Tổng quát, mỗi khối gồm $n$ chữ số cho trước có xác suất $10^{-n}$, nên các chữ số hành xử như các lần gieo một con xúc xắc cân đối có mười mặt.

Bây giờ cho $F_n$ là biến cố “không có chữ số 7 nào trong $n$ chữ số đầu tiên”. Nó là hợp của $9^n$ khoảng rời nhau có độ dài $10^{-n}$, nên $\mathbb{P}(F_n) = (9/10)^n$. Các biến cố $F_n$ giảm dần về biến cố “không có chữ số 7 nào trong toàn bộ các chữ số”. Theo tính liên tục từ trên, biến cố này có xác suất $\lim (9/10)^n = 0$. Vậy với xác suất 1, một điểm đều có chữ số 7 trong khai triển thập phân của nó.
:::

Một phản ví dụ: không có xác suất đều trên toàn bộ $\mathbb{R}$. Giả sử $\mathbb{P}$ là một xác suất trên các tập Borel của $\mathbb{R}$ gán cùng một xác suất $c$ cho mọi khoảng $[n, n + 1)$, $n \in \mathbb{Z}$. Họ đếm được các khoảng này rời nhau và có hợp là $\mathbb{R}$, nên $1 = \sum_{n \in \mathbb{Z}} c$, mà tổng này bằng $0$ hoặc $\infty$. Đây lại là lập luận đã dùng cho $\mathbb{N}$ ở @sec:ps-discrete.

## Cây kim của Buffon

Năm 1777, Georges-Louis Leclerc, Comte de Buffon, đặt ra một câu hỏi về một cây kim [@buffon1777]. Trên sàn nhà có các đường thẳng song song, cách đều nhau với khoảng cách $d$. Một cây kim có độ dài $\ell \le d$ rơi ngẫu nhiên xuống sàn. Khả năng cây kim cắt một đường thẳng là bao nhiêu? @fig:ps-buffon (a) vẽ một số cây kim; những cây kim tô màu nhấn cắt một đường thẳng.

::: figure fig:ps-buffon {fig=p1-geometric-probability width=1.0}
Cây kim của Buffon với $d = 2$ và $\ell = 1$. (a) Các cây kim rơi xuống các đường thẳng cách nhau $d$; các cây kim tô màu nhấn cắt một đường thẳng. (b) Một cây kim được biểu diễn bằng một điểm $(\theta, x)$ của hình chữ nhật $[0, \frac{\pi}{2}] \times [0, \frac{d}{2}]$; cây kim cắt một đường thẳng khi và chỉ khi điểm đó nằm trong miền tô đậm bên dưới đường cong $x = \frac{\ell}{2} \sin\theta$.
:::

Ta xây dựng mô hình theo ba bước, như trong một ví dụ mẫu.

Bước 1: không gian mẫu. Hai số xác định vị trí của cây kim so với các đường thẳng. Số thứ nhất là khoảng cách $x$ từ trung điểm của cây kim đến đường thẳng gần nhất, với $0 \le x \le \frac{d}{2}$. Số thứ hai là góc nhọn $\theta$ giữa cây kim và các đường thẳng, với $0 \le \theta \le \frac{\pi}{2}$. Vậy $\Omega = [0, \frac{\pi}{2}] \times [0, \frac{d}{2}]$.

Bước 2: xác suất. “Ngẫu nhiên” có nghĩa là không có vị trí nào và không có hướng nào được ưu tiên. Vì vậy ta lấy xác suất đều trên hình chữ nhật $\Omega$: xác suất của một miền bằng diện tích của miền đó chia cho diện tích $\frac{\pi d}{4}$ của $\Omega$.

Bước 3: biến cố. Nửa cây kim nằm về phía đường thẳng gần nhất vươn tới khoảng cách $\frac{\ell}{2} \sin\theta$ tính từ trung điểm, đo theo phương vuông góc với các đường thẳng. Vậy cây kim cắt đường thẳng khi và chỉ khi $x \le \frac{\ell}{2} \sin\theta$. Đây là miền tô đậm của @fig:ps-buffon (b).

Theo tích phân của học phần giải tích, diện tích của miền này là $\int_0^{\pi/2} \frac{\ell}{2} \sin\theta \, d\theta = \frac{\ell}{2}$. Vậy khả năng cây kim cắt một đường thẳng là
$$ \frac{\ell / 2}{\pi d / 4} = \frac{2 \ell}{\pi d} . $$
@exr:ps-buffon yêu cầu bạn kiểm tra từng bước. Với $\ell = 1$ và $d = 2$, khả năng đó là $\frac{1}{\pi} \approx 0.318$. Công thức có chứa $\pi$, nên việc đếm số lần cắt cho ta một ước lượng của $\pi$: nếu $h$ trong số $n$ cây kim cắt một đường thẳng thì $\frac{h}{n} \approx \frac{2\ell}{\pi d}$, và $\pi \approx \frac{2 \ell n}{d h}$.

::: algorithm alg:buffon (Mô phỏng cây kim của Buffon)
1. cho số lần thả $n$, độ dài $\ell$ và khoảng cách $d \ge \ell$
2. đặt $h = 0$
3. lặp lại $n$ lần
4. | lấy $x$ đều trong $[0, d/2]$ và một góc $\theta$ đều trong $[0, \pi/2]$
5. | nếu $x \le \frac{\ell}{2} \sin\theta$ thì đặt $h = h + 1$
6. trả về ước lượng $2 \ell n / (d h)$ của $\pi$
:::

::: lean alg:buffon
:::

Hàm Go dưới đây chạy vòng lặp của @alg:buffon. Hàm không dùng $\pi$ để lấy góc: nó lấy một điểm của hình vuông đơn vị cho đến khi điểm đó rơi vào phần tư hình tròn, và góc của điểm đó có phân phối đều. Vì vậy chương trình cho một ước lượng trung thực của $\pi$, chỉ dựa vào các cây kim.

```go file=examples/P1/buffon/buffon.go region=drop
for i := 0; i < n; i++ {
    x := d / 2 * rng.Float64() // distance of the centre to the nearest line
    s := Direction(rng)        // sine of the angle with the lines
    if Crosses(x, s, l) {
        hits++
    }
}
```

Với $\ell = 1$, $d = 2$ và một hạt giống cố định, chương trình cho các số đếm sau.

| số cây kim $n$ | số lần cắt $h$ | ước lượng của $\pi$ |
| --- | --- | --- |
| 100 | 38 | 2.6316 |
| 1000 | 335 | 2.9851 |
| 10000 | 3200 | 3.1250 |
| 100000 | 31909 | 3.1339 |
| 1000000 | 318748 | 3.1373 |

Các ước lượng tiến đến $\pi = 3.14159\ldots$, nhưng chậm. Một triệu cây kim chỉ cho hai chữ số thập phân đúng. Chương 11 giải thích lý do: sai số của một ước lượng như vậy giảm như $1/\sqrt{n}$.

::: pitfall pit:ps-uniform-which (Đều theo tọa độ nào?)
“Ngẫu nhiên” phải nói rõ đại lượng nào có phân phối đều. Trong mô hình của Buffon, góc $\theta$ có phân phối đều. Nếu thay vào đó ta lấy $\sin\theta$ đều trong $[0, 1]$, ta sẽ được một mô hình khác và một câu trả lời khác: khả năng cắt sẽ là $\frac{\ell}{2d}$, chứ không phải $\frac{2\ell}{\pi d}$. Chỉ thí nghiệm mới cho biết mô hình nào phù hợp với một cây kim thật, và với một cây kim thật thì góc đều là mô hình phù hợp.
:::

::: check chk:ps-uniform-interval
1. Với một điểm đều trong $[0, 1]$, tìm xác suất của $[0, \frac13] \cup (\frac12, \frac34)$ và của tập các điểm có chữ số thập phân đầu tiên là số lẻ.
2. Một điểm đều trong $[2, 6]$. Tìm xác suất để điểm đó nằm trong $[3, 3.5] \cup \{5\}$.
3. Trong mô hình của Buffon với $\ell = d$, khả năng cây kim cắt một đường thẳng là bao nhiêu? Nó lớn hơn hay nhỏ hơn $\frac12$?
:::
