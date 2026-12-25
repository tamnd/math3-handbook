---
title: "Mã nối tiếp"
source: content/D5-coding-theory/07-reed-solomon-bch/06-rsb-concatenation.md
source_hash: "0ea63ab4"
translator: agent
reviewed_by: ""
---

Còn một cách khác để đi từ một bảng chữ cái lớn xuống một bảng chữ cái nhỏ. Ta viết mỗi chữ cái lớn bằng các chữ cái nhỏ, và ta bảo vệ các chữ cái nhỏ này bằng một mã thứ hai.

## Hai mã nối nhau

::: definition def:rsb-concatenated (Mã nối tiếp)
Cho $C_{\mathrm{out}}$ là một mã $[N, K, D]$ trên $\mathbb{F}_{q^m}$, gọi là **mã ngoài**. Cho $C_{\mathrm{in}}$ là một mã $[n, m, d]$ trên $\mathbb{F}_q$, gọi là **mã trong**, và cho $\varphi \colon \mathbb{F}_{q^m} \to C_{\mathrm{in}}$ là một song ánh $\mathbb{F}_q$-tuyến tính. **Mã nối tiếp** là
$$ \{ (\varphi(c_1), \varphi(c_2), \dots, \varphi(c_N)) : c \in C_{\mathrm{out}} \} \subseteq \mathbb{F}_q^{Nn} . $$
:::

::: lean def:rsb-concatenated
:::

Số chiều của mã trong đúng bằng $m$, nên mỗi chữ cái của mã ngoài là một thông điệp của mã trong (@fig:rsb-concat). Một cơ sở của $\mathbb{F}_{q^m}$ và một ma trận sinh của $C_{\mathrm{in}}$ cho một ánh xạ $\varphi$ như vậy.

::: figure fig:rsb-concat {fig=d5-rsb-concat width=1}
Một từ mã của $\operatorname{RS}_8[7, 3]$ với các điểm $\alpha^0, \dots, \alpha^6$, và bên dưới mỗi chữ cái là từ mã của nó trong mã đơn hình $[7, 3, 4]$. Mỗi cột khác không có trọng số 4. Từ ngoài có năm chữ cái khác không, nên cả từ có trọng số 20.
:::

::: theorem thm:rsb-concatenated (Tham số của một mã nối tiếp)
Mã nối tiếp của một mã $[N, K, D]$ trên $\mathbb{F}_{q^m}$ và một mã $[n, m, d]$ trên $\mathbb{F}_q$ là một mã $[Nn, Km]$ trên $\mathbb{F}_q$. Khoảng cách tối thiểu của nó ít nhất là $dD$.
:::

::: proof
Ánh xạ $c \mapsto (\varphi(c_1), \dots, \varphi(c_N))$ là $\mathbb{F}_q$-tuyến tính và đơn ánh. Mã ngoài có $q^{mK}$ từ, nên ảnh có số chiều $Km$. Cho $c \ne 0$. Khi đó ít nhất $D$ chữ cái $c_i$ khác không. Với mỗi chữ cái đó, $\varphi(c_i)$ là một từ khác không của mã trong, với trọng số ít nhất là $d$. Vậy trọng số của cả từ ít nhất là $dD$.
:::

::: lean thm:rsb-concatenated
:::

Khoảng cách tối thiểu có thể lớn hơn $dD$. Với $\operatorname{RS}_8[7, 3, 5]$ và mã trong tầm thường $[3, 3, 1]$ trên $\mathbb{F}_2$, cận là 5, và `TestConcat` tìm được rằng mã $[21, 9]$ có $d = 6$.

::: algorithm alg:rsb-concat (Mã hóa bằng một mã nối tiếp)
1. đầu vào: thông điệp $m_0, \dots, m_{K-1} \in \mathbb{F}_{q^m}$, các điểm của mã ngoài, và một ma trận sinh $A$ cỡ $m \times n$ của mã trong
2. $c \leftarrow$ từ mã ngoài, theo @alg:rsb-encode
3. với $i = 1, \dots, N$: viết $c_i = \sum_s z_s \beta_s$ trong cơ sở $\beta_1, \dots, \beta_m$, và trả về hàng $z A$
:::

::: lean alg:rsb-concat
:::

Trong chương trình, $q$ là một số nguyên tố $p$, và cơ sở là $1, x, \dots, x^{m-1}$. Khi đó một phần tử của trường là một số mà các chữ số trong cơ số $p$ của nó là các tọa độ.

```go file=examples/D5/rs/rs.go region=concat
for _, s := range Encode(f, a, Ones(len(a)), message) {
    block := make([]int, len(inner[0]))
    for _, row := range inner {
        for i, x := range row {
            block[i] = (block[i] + s%p*x) % p
        }
        s /= p
    }
    word = append(word, block...)
}
```

## Mã ngắn bên trong mã dài

G. D. Forney đưa ra phép nối tiếp với bài toán sau trong đầu: tìm các mã có tốc độ gần dung lượng mà bộ giải mã không quá chậm [@forney1966]. Lấy một mã trong có độ dài khoảng $\log N$. Mã này ngắn đến mức việc tìm một mã tốt và việc giải mã theo từ mã gần nhất bằng một bảng đều tốn thời gian đa thức theo $N$. Mã ngoài là một mã Reed-Solomon. Nó sửa vài chữ cái mà bộ giải mã trong làm sai, và Chương 8 giải mã nó nhanh.

Cùng kế hoạch đó cho các mã dài có khoảng cách tốt.

::: proposition prop:rsb-zyablov (Cận Zyablov) {lean="none: dựa trên thm:cbd-varshamov"}
Cho $q$ là một lũy thừa của số nguyên tố, $\theta = 1 - 1/q$ và $0 < \delta < \theta$. Cho $h_q^{-1}$ là hàm ngược của $h_q$ trên $[0, \theta]$. Với mọi $r$ thỏa $0 < r < 1 - h_q(\delta)$ và mọi $\varepsilon > 0$, tồn tại các mã nối tiếp trên $\mathbb{F}_q$ có độ dài lớn tùy ý. Các mã đó có khoảng cách tương đối ít nhất là $\delta - \varepsilon$ và tốc độ ít nhất là
$$ r \Bigl( 1 - \frac{\delta}{h_q^{-1}(1 - r)} \Bigr) - \varepsilon . $$ {#eq:rsb-zyablov}
:::

Ta chỉ nêu ý tưởng. Hàm entropy và hàm ngược của nó là các hàm của @def:chan-entropy và @prop:chan-entropy-increasing. Theo @thm:cbd-asymptotic, có các mã trong với tốc độ gần $r$ và khoảng cách tương đối gần $h_q^{-1}(1 - r)$. Một mã Reed-Solomon ngoài với tốc độ $R$ có khoảng cách tương đối lớn hơn $1 - R$. Chọn $R$ sao cho tích $(1 - R) \, h_q^{-1}(1 - r)$ bằng $\delta$. Cách chọn $r$ tốt nhất cho cận Zyablov [@zyablov1971]. Một chứng minh đầy đủ có trong [@roth2006].

Với $q = 2$ và $\delta = 0.1$, giá trị tốt nhất là $0.142$, với $r$ gần $0.318$. Cận Gilbert-Varshamov hứa hẹn tốc độ $1 - h(0.1) = 0.531$. Vậy ta mất tốc độ, nhưng ta có thể dựng mã trong thời gian đa thức.

## Mã Justesen

Việc tìm mã trong bằng một bảng không phải là một công thức. Năm 1972, J. Justesen đã tránh việc tìm kiếm này. Ông lấy một mã trong khác nhau cho mỗi vị trí, từ một danh sách các mã mà phần lớn là mã tốt [@justesen1972].

::: proposition prop:rsb-justesen (Mã Justesen) {lean="none: chứng minh cần họ các mã trong của Justesen và các ước lượng entropy cho tổng nhị thức; chứng minh dài"}
Cho $0 < R < 1/2$. Tồn tại các mã tuyến tính nhị phân $C_1, C_2, \dots$, cho bởi các công thức tường minh, có độ dài tiến ra vô cùng và tốc độ tiến tới $R$. Với mỗi $\varepsilon > 0$, mọi mã trong số đó, trừ hữu hạn mã, có khoảng cách tương đối ít nhất là
$$ (1 - 2R) \, h^{-1}(1/2) - \varepsilon , \qquad h^{-1}(1/2) = 0.1100\ldots $$ {#eq:rsb-justesen}
Vậy các mã này, từ một chỉ số nào đó trở đi, tạo thành một [[asymptotically-good-codes|họ mã tốt tiệm cận]].
:::

*Ý tưởng.* Cho $\alpha$ sinh ra $\mathbb{F}_{2^m}^\times$ và đặt $N = 2^m - 1$. Mã ngoài là $\operatorname{RS}_{2^m}[N, K]$ với $K/N$ gần $2R$. Mã trong thứ $i$ là
$$ \{ (x, \alpha^i x) : x \in \mathbb{F}_{2^m} \} \qquad (0 \le i < N) , $$ {#eq:rsb-wozencraft}
được xem như một mã nhị phân $[2m, m]$. Danh sách mã này là tập hợp Wozencraft. Một cặp khác không $(x, y)$ nằm trong nhiều nhất một mã trong số đó, vì $x \ne 0$ và $y$ xác định $\alpha^i = y/x$. Số từ nhị phân độ dài $2m$ có trọng số nhiều nhất là $2m\omega$ không vượt quá $2^{2m h(\omega)}$ (@thm:chan-ball-entropy). Với $\omega < h^{-1}(1/2)$, số này là một phần nhỏ dần về 0 của $N$. Vậy hầu hết các mã trong có khoảng cách tương đối lớn hơn $\omega$. Một từ mã khác không có nhiều hơn $N - K$ khối khác không, và gần như mọi khối đó có ít nhất $2m\omega$ số 1. @exr:rsb-wozencraft làm chính xác lập luận này.

Mã Justesen nằm trong số các mã tốt tiệm cận đầu tiên có một cách dựng tường minh. Các mã ngẫu nhiên của Chương 4 tốt hơn, nhưng ở đó ta chỉ biết rằng chúng tồn tại.

## Danh sách từ bộ giải mã trong {#sec:rsb-link-d16}

Bộ giải mã trong có thể cho nhiều hơn một đáp án. Nếu nó trả về một danh sách ngắn cho mỗi khối, bộ giải mã ngoài phải tìm mọi từ mã khớp với nhiều danh sách. Chương 13 đưa ra các bộ giải mã như vậy cho mã Reed-Solomon. D16 dùng mã nối tiếp với giải mã danh sách để dựng các đối tượng trông như ngẫu nhiên, chẳng hạn các bộ trích xuất.

::: check chk:rsb-concatenation
1. Tìm các tham số và cận khoảng cách của mã nối tiếp của $\operatorname{RS}_4[4, 2]$ với mã nhị phân $[3, 2, 2]$.
2. Vì sao $\varphi$ phải là $\mathbb{F}_q$-tuyến tính trong @def:rsb-concatenated? Điều gì vẫn đúng với mọi song ánh?
3. Với $R = 1/4$, hãy tính giới hạn của cận @eq:rsb-justesen khi $\varepsilon \to 0$.
:::
