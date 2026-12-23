---
title: "Tính đối xứng và sơ đồ nâng"
source: content/C6-signal-processing/07-wavelets/08-wvlt-lifting.md
source_hash: "face5edb"
translator: agent
reviewed_by: ""
---

Các bộ lọc của @thm:wvlt-daubechies với $p \ge 2$ không đối xứng, và các hàm trong @fig:wvlt-daubechies nghiêng về một phía. Với một ảnh thì đây là một nhược điểm. Một bộ lọc đối xứng đối xử với bên trái và bên phải như nhau, và nó có thể kéo dài một bản ghi bằng phép phản xạ tại hai đầu. Nhưng tính đối xứng và các bản dời trực chuẩn không đi cùng nhau.

::: proposition prop:wvlt-symmetric (Các bộ lọc đối xứng) {lean="none: the case of the symmetric real conjugate mirror filter needs a computation with the Fourier series of the filter and its polynomial factors, which has no short proof from Mathlib"}
Cho $h$ là một bộ lọc gương liên hợp thực có hữu hạn hệ số và có tổng $\sqrt2$. Nếu $h[M - n] = h[n]$ với một số nguyên $M$ nào đó và mọi $n$, thì $h$ có đúng hai hệ số khác không, và cả hai là $\frac{1}{\sqrt2}$.
:::

Vậy một bộ lọc như thế là bộ lọc Haar, có thể đã bị kéo giãn và dời đi, như trong @ex:wvlt-stretched. Ý tưởng của chứng minh là với $M$ lẻ, các hệ số ở vị trí lẻ là các hệ số ở vị trí chẵn theo thứ tự ngược lại. Khi đó @eq:wvlt-cmf ấn định độ lớn của một đa thức lượng giác tại mọi tần số. @exr:wvlt-symmetric nêu các bước.

## Hai cặp bộ lọc

Lối ra là dùng một cặp bộ lọc cho phần phân tích và một cặp khác cho phần tổng hợp. @prop:wvlt-perfect-reconstruction cho phép điều này. Cho $h$ và $\tilde h$ là các bộ lọc hữu hạn với
$$ m_0(\omega) \, \overline{\tilde m_0(\omega)} + m_0(\omega + \pi) \, \overline{\tilde m_0(\omega + \pi)} = 1 , $$ {#eq:wvlt-two-filters}
và đặt $g[n] = (-1)^n \overline{\tilde h[1 - n]}$ và $\tilde g[n] = (-1)^n \overline{h[1 - n]}$. Khi đó @eq:wvlt-m1 đúng với $\tilde m_0$ cho $m_1$ và với $m_0$ cho $\tilde m_1$, và cả hai phương trình của @eq:wvlt-perfect được suy ra. Với $\tilde h = h$, ta trở lại các bộ lọc gương liên hợp.

::: definition def:wvlt-biorthogonal (Sóng con song trực giao) {lean="none: Mathlib has no dilation and translation operators on L^2 of the line, so biorthogonal wavelets have no short definition there"}
Hai hàm $\psi, \tilde\psi \in L^2(\mathbb{R})$ là một cặp **sóng con song trực giao** nếu
$$ \langle \tilde\psi_{j, k}, \psi_{j', k'} \rangle = \begin{cases} 1 & (j, k) = (j', k') , \\ 0 & \text{trong trường hợp khác} , \end{cases} \qquad f = \sum_{j, k} \langle \tilde\psi_{j, k}, f \rangle \, \psi_{j, k} \quad \text{với mọi } f \in L^2(\mathbb{R}) . $$ {#eq:wvlt-biorthogonal}
Ở đây chuỗi hội tụ trong $L^2(\mathbb{R})$, với mọi thứ tự của các số hạng.
:::

Sóng con $\tilde\psi$ đo tín hiệu, và $\psi$ dựng lại nó. Năng lượng của các hệ số không còn đúng bằng năng lượng của $f$.

::: example ex:wvlt-five-three (Cặp có 5 và 3 hệ số)
Phương trình @eq:wvlt-bezout với $p = 2$ là $(1 - y)^2 (1 + 2y) + y^2 (3 - 2y) = 1$. Ta đã dùng nó với một nhân tử và liên hợp của nhân tử đó. Bây giờ ta giao $1 - y$ cho $m_0$ và $(1 - y)(1 + 2y)$ cho $\tilde m_0$. Cả hai là hàm thực và chẵn. Với $2 \cos \omega = e^{i\omega} + e^{-i\omega}$, các hệ số của bộ lọc là
$$ h = \tfrac{\sqrt2}{4} \, (1, 2, 1) , \qquad \tilde h = \tfrac{\sqrt2}{8} \, (-1, 2, 6, 2, -1) , $$ {#eq:wvlt-five-three}
cả hai có điểm giữa tại $n = 0$, và @eq:wvlt-two-filters đúng. Hàm tổng hợp $\varphi$ là hàm mái nhà của @ex:wvlt-hat, dời về điểm giữa. Hai sóng con đối xứng quanh $\frac12$, và mỗi sóng con có hai mômen triệt tiêu.
:::

Cohen, Daubechies và Feauveau tìm ra khi nào các bộ lọc như vậy cho các sóng con song trực giao, và dựng các cặp đối xứng có số mômen triệt tiêu tùy ý. Cặp @eq:wvlt-five-three là một trong các cặp của họ [@cohendaubechiesfeauveau1992].

## Sơ đồ nâng

Có một cách đơn giản để dựng các dàn bộ lọc không thể thất bại. Tách một dãy $x$ thành các mẫu chẵn và các mẫu lẻ, $e[k] = x[2k]$ và $o[k] = x[2k + 1]$. Trong một tín hiệu trơn, các mẫu chẵn kề bên dự đoán tốt mỗi mẫu lẻ. Vậy ta giữ sai số của dự đoán, rồi dùng nó để hiệu chỉnh các mẫu chẵn:
$$ d = o - P(e) , \qquad s = e + U(d) . $$ {#eq:wvlt-lifting}

::: proposition prop:wvlt-lifting (Phép nâng)
Cho $P$ và $U$ là các ánh xạ bất kỳ từ tập mọi dãy vào chính nó. Khi đó $x \mapsto (s, d)$ trong @eq:wvlt-lifting là đơn ánh và toàn ánh, với nghịch đảo
$$ e = s - U(d) , \qquad o = d + P(e) . $$ {#eq:wvlt-lifting-back}
Nếu $P$ và $U$ đưa các dãy số nguyên đến các dãy số nguyên, thì ánh xạ này cũng là đơn ánh và toàn ánh giữa các dãy số nguyên.
:::

::: lean prop:wvlt-lifting
:::

Chứng minh như sau: mỗi bước được hoàn tác bằng chính bước đó với dấu ngược lại, vì nó chỉ thay đổi một nửa dữ liệu bằng một hàm của nửa kia (@exr:wvlt-lifting). Đây là **sơ đồ nâng** của Sweldens. Các ánh xạ $P$ và $U$ không nhất thiết tuyến tính, nên chúng có thể chứa phép làm tròn.

Nếu $P$ là trung bình của hai mẫu chẵn kề bên và $U$ là một phần tư tổng của hai chi tiết kề bên, ta được
$$ d[k] = x[2k + 1] - \frac{x[2k] + x[2k + 2]}{2} , \qquad s[k] = x[2k] + \frac{d[k - 1] + d[k]}{4} . $$ {#eq:wvlt-lifting-five-three}
Thay $d$ vào công thức thứ hai. Khi đó $s$ có các hệ số $\frac18 (-1, 2, 6, 2, -1)$, tức là bộ lọc $\tilde h$ của @eq:wvlt-five-three sai khác thừa số $\sqrt2$. Các hệ số của $d$ là $(-\frac12, 1, -\frac12)$, tức là bộ lọc $\tilde g$ sai khác thừa số $-\sqrt2$. Vậy, sai khác các thừa số này, đây là phép biến đổi của cặp có 5 và 3 hệ số. Nó cần ít phép tính hơn hai bộ lọc, và không cần thêm chỗ thứ hai trong bộ nhớ.

::: algorithm alg:wvlt-lifting (Phép biến đổi số nguyên với 5 và 3 hệ số)
1. đầu vào: các số nguyên $x[0], \dots, x[N - 1]$ với $N$ chẵn
2. đặt $x[N] = x[N - 2]$; với $0 \le k < \frac N2$ đặt $d[k] = x[2k + 1] - \lfloor (x[2k] + x[2k + 2])/2 \rfloor$
3. đặt $d[-1] = d[0]$; với $0 \le k < \frac N2$ đặt $s[k] = x[2k] + \lfloor (d[k - 1] + d[k] + 2)/4 \rfloor$
4. đầu ra: $s$ và $d$
5. chiều ngược lại: trước hết $x[2k] = s[k] - \lfloor (d[k - 1] + d[k] + 2)/4 \rfloor$ với mọi $k$, sau đó $x[2k + 1] = d[k] + \lfloor (x[2k] + x[2k + 2])/2 \rfloor$
:::

```go file=examples/C6/wavelet/wavelet.go region=lift

// Lift computes the integer transform with 5 and 3 taps. A shift to the
// right by one bit is a division by 2, rounded down.
func Lift(x []int) (s, d []int) {
    N := len(x)
    s, d = make([]int, N/2), make([]int, N/2)
    for k := range d {
        d[k] = x[2*k+1] - predict(x, k)
    }
    for k := range s {
        s[k] = x[2*k] + correct(d, k)
    }
    return s, d
}

// Unlift undoes Lift.
func Unlift(s, d []int) []int {
    x := make([]int, 2*len(s))
    for k := range s {
        x[2*k] = s[k] - correct(d, k)
    }
    for k := range d {
        x[2*k+1] = d[k] + predict(x, k)
    }
    return x
}

func predict(x []int, k int) int {
    right := min(2*k+2, len(x)-2)
    return (x[2*k] + x[right]) >> 1
}

func correct(d []int, k int) int {
    return (d[max(k-1, 0)] + d[k] + 2) >> 2
}

```

::: example ex:wvlt-lifting (Tín hiệu khối với số nguyên)
Với $x = (3, 5, 4, 8, 13, 11, 7, 5)$ và $x[8] = x[6] = 7$, các chi tiết là
$$ d = \big( 5 - 3 , \ 8 - \lfloor \tfrac{17}{2} \rfloor , \ 11 - 10 , \ 5 - 7 \big) = (2, 0, 1, -2) . $$
Các số hiệu chỉnh $\lfloor (d[k - 1] + d[k] + 2)/4 \rfloor$ là $1$, $1$, $0$, $0$. Vậy $s = (4, 5, 13, 7)$. Bước 5 trừ đi chính các số hiệu chỉnh này và lấy lại các mẫu chẵn $3$, $4$, $13$, $7$. Sau đó nó cộng chính các dự đoán $3$, $8$, $10$, $7$ và được các mẫu lẻ. Việc làm tròn không làm mất gì.
:::

Định dạng ảnh JPEG 2000 dùng phép biến đổi này để nén không mất thông tin. Phương pháp này là tổng quát: mọi dàn bộ lọc hữu hạn có tái tạo hoàn hảo là một tích các bước nâng, sai khác các thừa số hằng và các phép dời. Daubechies và Sweldens chứng minh điều này năm 1998, bằng thuật toán Euclid cho các đa thức theo $e^{i\omega}$ và $e^{-i\omega}$ [@mallat2009, Section 7.8].

::: check chk:wvlt-lifting
1. Bộ lọc Haar $h[0] = h[1] = \frac{1}{\sqrt2}$ đối xứng với $M$ nào? $M$ có thể chẵn với một bộ lọc khác trong @prop:wvlt-symmetric không?
2. Trong @eq:wvlt-lifting, cho $P(e) = e$ và $U(d) = \frac d2$. Đây là phép biến đổi nào?
3. Thực hiện chiều ngược lại của @alg:wvlt-lifting với $s = (4, 5)$ và $d = (2, 0)$.
:::
