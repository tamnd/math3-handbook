---
title: "Phân phối Gauss trên dàn"
source: content/C9-cryptography/10-learning-with-errors/07-latw-gaussian.md
source_hash: "ce56a6d6"
translator: agent
reviewed_by: ""
---

Các chứng minh của Ajtai và Regev biến một dàn thành tính ngẫu nhiên đều. Chúng chọn một điểm ngẫu nhiên của dàn, rút gọn điểm đó theo môđun một dàn thưa hơn, và cần kết quả gần với phân phối đều. Công cụ cho việc này là hàm Gauss trên một dàn. Khi độ rộng của hàm vượt qua một ngưỡng, là tham số làm trơn, khối lượng Gauss của mọi lớp kề của dàn đều bằng nhau, sai khác một lượng rất nhỏ. Mục này chứng minh sự kiện đó từ một dạng của công thức tổng Poisson.

## Hàm Gauss

Với $s > 0$ và $x \in \mathbb{R}^n$, đặt
$$ \rho_s(x) = e^{-\pi \lvert x \rvert^2 / s^2} , \qquad \rho_s(S) = \sum_{x \in S} \rho_s(x) $$ {#eq:latw-rho}
với một tập đếm được $S$. Tích phân của $\rho_s$ trên $\mathbb{R}^n$ bằng $s^n$. Vậy $s^{-n} \rho_s$ là một hàm mật độ, và đó là mật độ của $n$ phân phối chuẩn $\mathcal{N}(0, \sigma^2)$ độc lập của @def:normal-law với $\sigma = s/\sqrt{2\pi}$, vì $\pi \lvert x \rvert^2 / s^2 = \lvert x \rvert^2/(2\sigma^2)$. Mật mã học trên dàn viết $s$ chứ không viết $\sigma$, vì khi đó thừa số $\pi$ biến mất khỏi các công thức dưới đây.

::: definition def:latw-discrete-gaussian (Phân phối Gauss rời rạc)
Cho $L$ là một dàn, $c \in \mathbb{R}^n$ và $s > 0$. **Phân phối Gauss rời rạc** $D_{L + c, s}$ là phân phối trên lớp kề $L + c$ cho bởi
$$ D_{L + c, s}(x) = \frac{\rho_s(x)}{\rho_s(L + c)} \qquad (x \in L + c) . $$
:::

Tổng $\rho_s(L + c)$ hữu hạn, vì một quả cầu bán kính $r$ chứa không quá một hằng số nhân $r^n$ điểm của $L + c$. Với một hàm Gauss rộng, $D_{L,s}$ trông như một mẫu của phân phối chuẩn liên tục, được làm tròn về dàn. Với một hàm Gauss hẹp, phân phối này gần như luôn bằng $0$. Trên $L = \mathbb{Z}$, phân phối $D_{\mathbb{Z}, 1}$ nhận giá trị $0$ với xác suất $0.9204$. Phân phối $D_{\mathbb{Z}, 2}$ nhận giá trị đó với xác suất $0.49999651$, và phương sai của nó là $0.636508$, so với $\sigma^2 = 4/(2\pi) = 0.636620$ của phân phối liên tục.

## Công thức tổng Poisson cho hàm Gauss

Biến đổi Fourier biến $\rho_s$ thành $s^n \rho_{1/s}$: một hàm Gauss rộng trở thành một hàm Gauss hẹp. Công thức tổng Poisson biến một tổng trên $L$ thành một tổng trên dàn đối ngẫu $L^*$. Hai điều này cùng nhau cho công thức mà cả mục dựa vào.

::: proposition prop:latw-poisson (Khối lượng Gauss của một lớp kề)
Cho $L$ là một dàn hạng đầy đủ trong $\mathbb{R}^n$, cho $s > 0$ và $x \in \mathbb{R}^n$. Khi đó
$$ \rho_s(L + x) = \frac{s^n}{\det L} \sum_{w \in L^*} \rho_{1/s}(w)\, e^{2\pi i \langle w, x \rangle} . $$ {#eq:latw-poisson}
:::

Mục 10.9 suy ra @eq:latw-poisson từ công thức tổng Poisson cho dàn của N8 và tính tự đối ngẫu của hàm Gauss qua biến đổi Fourier. Ở đây ta kiểm tra công thức trong trường hợp $L = \mathbb{Z}$, $x = 0$. Khi đó $L^* = \mathbb{Z}$, và công thức nói rằng $\sum_k e^{-\pi k^2/s^2} = s \sum_k e^{-\pi s^2 k^2}$. Với hàm theta của @def:gz-theta, đẳng thức này là $\theta(1/s^2) = s\, \theta(s^2)$, tức là @prop:gz-theta với $t = s^2$.

Hai đặc điểm của @eq:latw-poisson là quan trọng. Số hạng $w = 0$ cho $s^n / \det L$, như nhau với mọi lớp kề. Mọi số hạng khác có giá trị tuyệt đối không vượt quá $\rho_{1/s}(w)$, và số này rất nhỏ khi $s$ lớn so với $1 / \lvert w \rvert$. Vậy khối lượng của các lớp kề sai khác $s^n/\det L$ không quá $\frac{s^n}{\det L} \rho_{1/s}(L^* \setminus \{0\})$.

## Tham số làm trơn

::: definition def:latw-smoothing (Tham số làm trơn)
Cho $L$ là một dàn hạng đầy đủ và $\varepsilon > 0$. **Tham số làm trơn** $\eta_\varepsilon(L)$ là số $s > 0$ nhỏ nhất thỏa mãn $\rho_{1/s}(L^* \setminus \{0\}) \le \varepsilon$.
:::

Số $s$ nhỏ nhất này tồn tại. Tổng $\rho_{1/s}(L^* \setminus \{0\}) = \sum_{w \ne 0} e^{-\pi s^2 \lvert w \rvert^2}$ liên tục và giảm ngặt theo $s$. Tổng tiến về $0$ khi $s \to \infty$, và tiến ra vô cùng khi $s \to 0$. Co giãn dàn thì tham số cũng co giãn theo: $(cL)^* = c^{-1} L^*$, nên $\eta_\varepsilon(cL) = c\, \eta_\varepsilon(L)$ với $c > 0$.

::: lemma lem:latw-smoothing (Làm trơn)
Cho $L$ là một dàn hạng đầy đủ trong $\mathbb{R}^n$, cho $0 < \varepsilon < 1$, và cho $s \ge \eta_\varepsilon(L)$.

(a) Với mọi $x \in \mathbb{R}^n$, $\rho_s(L + x)$ nằm giữa $(1 - \varepsilon) s^n / \det L$ và $(1 + \varepsilon) s^n / \det L$.

(b) Cho $Y$ có mật độ $s^{-n} \rho_s$ trên $\mathbb{R}^n$, và cho $\mathcal{P}$ là một ô của $L$. Điểm $Y \bmod L$ của $\mathcal{P}$ cách phân phối đều trên $\mathcal{P}$ không quá $\varepsilon/2$ theo khoảng cách biến phân toàn phần.

(c) Cho $L'$ là một dàn với $L \subseteq L'$, khi đó $L$ có chỉ số hữu hạn trong $L'$. Lớp kề $X + L$ của một mẫu $X$ của $D_{L', s}$ cách phân phối đều trên $L'/L$ không quá $\varepsilon/(1 - \varepsilon)$ theo khoảng cách biến phân toàn phần.

(d) $\eta_\varepsilon(L) \ge \sqrt{\ln(2/\varepsilon)/\pi} \, / \lambda_1(L^*)$.
:::

::: proof
(a) Trong @eq:latw-poisson, số hạng $w = 0$ bằng $1$, và tổng giá trị tuyệt đối của các số hạng còn lại không vượt quá $\rho_{1/s}(L^* \setminus \{0\})$. Số đó không vượt quá $\varepsilon$, vì $s \ge \eta_\varepsilon(L)$ và tổng giảm theo $s$. Tổng là một số thực, vì các số hạng ứng với $w$ và $-w$ là liên hợp của nhau.

(b) Mật độ của $Y \bmod L$ tại $x \in \mathcal{P}$ là tổng của mật độ của $Y$ trên $x + L$, tức là $f(x) = s^{-n} \rho_s(L + x)$. Theo (a), $\lvert f(x) - 1/\det L \rvert \le \varepsilon / \det L$. Lấy tích phân trên $\mathcal{P}$, có thể tích $\det L$: khoảng cách biến phân toàn phần là $\frac12 \int_{\mathcal{P}} \lvert f(x) - \frac{1}{\det L} \rvert \, dx \le \frac{\varepsilon}{2}$.

(c) Đặt $k = [L' : L]$. Lớp kề $c + L$ với $c \in L'$ có xác suất $\rho_s(c + L) / \rho_s(L')$. Theo (a), tử số nằm trong $[1 - \varepsilon, 1 + \varepsilon]\, s^n/\det L$. Mẫu số là tổng của $k$ tử số, nên mẫu số nằm trong $[1 - \varepsilon, 1 + \varepsilon]\, k s^n/\det L$. Vậy xác suất nằm giữa $\frac{1 - \varepsilon}{1 + \varepsilon} \frac1k$ và $\frac{1 + \varepsilon}{1 - \varepsilon} \frac1k$, và nó sai khác $\frac1k$ không quá $\frac{2\varepsilon}{1 - \varepsilon} \frac1k$. Một nửa tổng trên $k$ lớp kề không vượt quá $\frac{\varepsilon}{1 - \varepsilon}$.

(d) Cho $w \in L^*$ có $\lvert w \rvert = \lambda_1(L^*)$, và đặt $s = \eta_\varepsilon(L)$. Chỉ riêng hai vectơ $w$ và $-w$ đã cho $\varepsilon \ge \rho_{1/s}(L^* \setminus \{0\}) \ge 2 e^{-\pi s^2 \lambda_1(L^*)^2}$. Lấy lôgarit và giải ra $s$.
:::

Phần (c) là dạng mà các phép quy dẫn dùng. Lấy $L'$ là một dàn $\Lambda$ và $L = q\Lambda$. Khi đó $\Lambda / q\Lambda$ là nhóm $\mathbb{Z}_q^n$: một điểm $v = aB$ của $\Lambda$, với cơ sở $B$, có lớp $a \bmod q$. Vậy nếu $s \ge \eta_\varepsilon(q\Lambda) = q\, \eta_\varepsilon(\Lambda)$ thì các hệ số theo môđun $q$ của một mẫu của $D_{\Lambda, s}$ cách phân phối đều trên $\mathbb{Z}_q^n$ không quá $\varepsilon/(1-\varepsilon)$. Đó là cách một điểm của dàn trở thành một cột của $A$.

Phần (d) cho một cận dưới. Người ta cũng biết một cận trên theo các cực tiểu liên tiếp của chính $L$. Micciancio và Regev đã chứng minh
$$ \eta_\varepsilon(L) \le \sqrt{\frac{\ln(2n(1 + 1/\varepsilon))}{\pi}} \; \lambda_n(L) $$ {#eq:latw-smoothing-upper}
với mọi dàn $L$ hạng $n$ [@micciancioregev2007]. Với $\varepsilon$ không đáng kể, chẳng hạn $\varepsilon = 2^{-n}$, thừa số này vào khoảng $\sqrt n$. Vậy tham số làm trơn không bao giờ vượt xa $\lambda_n(L)$. Ta dùng @eq:latw-smoothing-upper mà không chứng minh.

## Ví dụ với các số nguyên

Với $L = \mathbb{Z}$, dàn đối ngẫu là $\mathbb{Z}$, và $\rho_{1/s}(\mathbb{Z} \setminus \{0\}) = 2 \sum_{k \ge 1} e^{-\pi s^2 k^2}$. Hàm Go dưới đây tính tổng này.

```go file=examples/C9/lattices/regev.go region=gauss
// GaussTail returns the sum of exp(-pi s^2 k^2) over the nonzero integers k.
// It is the mass of the Gaussian of width 1/s on the nonzero points of the
// dual lattice of Z, which is Z again.
func GaussTail(s float64) float64 {
    sum := 0.0
    for k := 1.0; ; k++ {
        term := math.Exp(-math.Pi * s * s * k * k)
        if term < 1e-300 {
            return 2 * sum
        }
        sum += term
    }
}
```

Hàm cho $1.5000$ tại $s = 0.4$, $0.0864348$ tại $s = 1$, $0.00170288$ tại $s = 1.5$ và $6.97468 \cdot 10^{-6}$ tại $s = 2$. Vậy $\eta_\varepsilon(\mathbb{Z}) = 2$ với $\varepsilon = 6.97 \cdot 10^{-6}$. Ở đây cận (d) rất sát: với $\varepsilon = 2^{-20}$, giá trị đúng là $\eta_\varepsilon(\mathbb{Z}) = 2.15252$, và (d) cũng cho $\sqrt{\ln(2^{21})/\pi} = 2.15252$, vì hai số hạng $k = \pm 1$ chiếm gần hết tổng. @fig:latw-smoothing cho thấy khối lượng của các lớp kề.

::: figure fig:latw-smoothing {fig=c9-latw-smoothing width=0.86}
Khối lượng của lớp kề $\rho_s(\mathbb{Z} + x)/s$ với $0 \le x \le 1$ và ba độ rộng. Với $s = 0.4$ (màu mực, nét chấm), khối lượng đi từ $2.5$ tại $x = 0$ xuống $0.037$ tại $x = \frac12$. Với $s = 1$ (màu mực), khối lượng cách $1$ không quá $0.0864$. Với $s = 2$ (màu nhấn), khối lượng sai khác $1$ ít hơn $7 \cdot 10^{-6}$, không nhìn thấy được: mọi lớp kề có cùng khối lượng.
:::

::: example ex:latw-smoothing (Làm trơn dàn xuyên suốt)
Dàn xuyên suốt $L$ có $L^* = \frac{1}{11}\{(u, v) \in \mathbb{Z}^2 : u + 3v \equiv 0 \pmod{11}\}$, với các vectơ đối ngẫu ngắn nhất $\pm\frac{1}{11}(3, -1)$ có độ dài $0.2875$. Theo (d), $\eta_\varepsilon(L) \ge \sqrt{\ln(2/\varepsilon)/\pi}/0.2875$, và số này bằng $7.49$ với $\varepsilon = 2^{-20}$. Cận trên @eq:latw-smoothing-upper với $n = 2$ và $\lambda_2(L) = \sqrt{13}$ cho $\eta_\varepsilon(L) \le \sqrt{\ln(4(1 + 2^{20}))/\pi} \cdot 3.6056 = 7.94$. Một phép tìm kiếm số trên dàn đối ngẫu cho giá trị đúng $7.4908$, chỉ hơi lớn hơn cận dưới. Vậy một hàm Gauss có độ rộng $s = 7.5$ trên dàn xuyên suốt có cùng khối lượng trên mọi lớp kề, sai khác một sai số tương đối $2^{-20}$.
:::

::: pitfall pit:latw-sigma-s (Độ rộng không phải là độ lệch chuẩn)
Tham số $s$ của $\rho_s$ bằng $\sqrt{2\pi}$ lần độ lệch chuẩn $\sigma$ của phân phối chuẩn tương ứng. Các bài báo và các thư viện không thống nhất: có nơi viết $D_{L,\sigma}$ với độ lệch chuẩn, có nơi viết với $s$. Một thừa số $\sqrt{2\pi} \approx 2.5$ trong độ rộng của các lỗi làm thay đổi độ an toàn của một lược đồ, nên hãy kiểm tra xem một nguồn muốn nói đến đại lượng nào trước khi chép các tham số của nguồn đó.
:::

::: check chk:latw-gaussian
1. Tính $\rho_s(\mathbb{Z})$ với $s = 1$ từ các số ở trên, và xác suất để $D_{\mathbb{Z}, 1}$ nhận giá trị $0$.
2. Chỉ ra trực tiếp từ định nghĩa rằng $\eta_\varepsilon(2\mathbb{Z}) = 2\eta_\varepsilon(\mathbb{Z})$.
3. Với những $s$ nào thì phần (c) của @lem:latw-smoothing nói rằng $D_{\mathbb{Z}, s} \bmod 2$ cách một bit cân bằng không quá $0.01$?
:::
