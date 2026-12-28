---
title: "Ở sát biên"
source: content/N24-integral-equations/12-numerical-methods/07-nyst-close.md
source_hash: "b8a17367"
translator: agent
reviewed_by: ""
---

Nghiệm của một phương trình tích phân biên là một mật độ trên đường cong, và các giá trị của mật độ này tại các nút có thể có 14 chữ số đúng. Nhưng để tính thế vị của mật độ này tại một điểm $x$, ta cần thêm một tích phân, và nhân của tích phân đó có một cực điểm ở khoảng cách bằng khoảng cách từ $x$ đến đường cong. Trong @sec:layr-opening, với 64 nút, tổng có sai số $.0085$ tại điểm $(1.9, 0)$, trong khi mật độ đúng đến mức sai số làm tròn. Điều tương tự xảy ra với một tích phân Cauchy trong @ex:plem-distances. Trước hết ta xét một ví dụ trong đó tổng có dạng đóng, và sau đó sửa sai số này theo ba cách.

## Một ví dụ có dạng đóng

::: proposition prop:nyst-close-example (Tích phân Cauchy của hằng số 1) {lean="none: thư viện không có công thức hình thang cho hàm tuần hoàn"}
Cho $\gamma(t) = e^{it}$, cho $\zeta_j = e^{2\pi ij/N}$ với $0 \le j < N$, và cho $S_N(z)$ là giá trị của công thức với $N$ bước bằng nhau đối với tích phân $\frac{1}{2\pi i} \int_{|\zeta| = 1} \frac{d\zeta}{\zeta - z}$. Với mọi $z$ thỏa mãn $z^N \ne 1$,
$$ S_N(z) = \frac1N \sum_{j=0}^{N-1} \frac{\zeta_j}{\zeta_j - z} = \frac{1}{1 - z^N} . $$ {#eq:nyst-close-sum}
Tích phân bằng 1 với $|z| < 1$ và bằng 0 với $|z| > 1$. Vậy sai số là $\frac{z^N}{1 - z^N}$ ở phía trong và $\frac{1}{1 - z^N}$ ở phía ngoài. Cho $0 < d < 1$. Tại mỗi điểm với $|z| = 1 - d$ hoặc $|z| = \frac{1}{1 - d}$, sai số không vượt quá
$$ \frac{e^{-dN}}{1 - e^{-dN}} . $$
Sai số nhỏ hơn $\varepsilon$ khi $N \ge \frac1d \log \big( 1 + \frac1\varepsilon \big)$. Tại điểm $z = 1 - d$, sai số ít nhất là $(1 - d)^N$.
:::

::: proof
Với $\zeta = e^{it}$, ta có $\frac{1}{2\pi i} d\zeta = \frac{1}{2\pi} \zeta \, dt$, nên trọng số của mỗi nút là $\frac{\zeta_j}{N}$. Cho $|z| < 1$. Chuỗi hình học cho
$$ \frac1N \sum_j \frac{1}{1 - z \zeta_j^{-1}} = \sum_{m=0}^\infty z^m \cdot \frac1N \sum_j \zeta_j^{-m} . $$
Giá trị trung bình ở bên trong bằng 1 nếu $N$ chia hết $m$, và bằng 0 trong các trường hợp khác. Vậy tổng là $\sum_{l \ge 0} z^{lN} = \frac{1}{1 - z^N}$. Hai vế của @eq:nyst-close-sum là các hàm hữu tỉ của $z$, nên chúng bằng nhau ở mọi chỗ mà chúng xác định. Để ước lượng sai số, đặt $q = (1 - d)^N$. Khi đó $q \le e^{-dN}$. Với $|z| = 1 - d$, sai số không vượt quá $\frac{q}{1 - q}$. Với $|z| = \frac{1}{1 - d}$, sai số không vượt quá $\frac{1}{q^{-1} - 1}$, và đây là cùng một số. Hàm $\frac{q}{1 - q}$ tăng theo $q$. Với $q \le e^{-dN}$, cận $\frac{1}{e^{dN} - 1}$ không vượt quá $\varepsilon$ nếu $e^{dN} \ge 1 + \frac1\varepsilon$. Với $z = 1 - d$, sai số là $\frac{q}{1 - q} \ge q$.
:::

Hàm dưới dấu tích phân ở đây đơn giản hết mức, vậy mà cận chỉ phụ thuộc vào tích $dN$. Khoảng cách giữa các nút là $h = \frac{2\pi}{N}$, và $e^{-dN} = e^{-2\pi d/h}$. Vậy sai số là một hàm của $\frac dh$. Ở khoảng cách $h$, sai số vào khoảng $1.9 \cdot 10^{-3}$, và ở khoảng cách $5h$, sai số vào khoảng $2.3 \cdot 10^{-14}$. Với một đường cong tổng quát, @thm:nyst-periodic cho cùng một bức tranh. Hàm $\gamma(\tau) - z$ bằng 0 ở gần $\tau = t_0 + \frac{id}{|\gamma'(t_0)|}$ hoặc ở gần số liên hợp của số này, trong đó $\gamma(t_0)$ là điểm của $\Gamma$ gần $z$ nhất. Các nút ở gần $\gamma(t_0)$ cách nhau $h \approx \frac{2\pi}{N} |\gamma'(t_0)|$, và sai số lại vào khoảng $e^{-2\pi d/h}$. A. H. Barnett gọi điều này là quy tắc 5h [@barnett2014]: ở khoảng cách $5h$ hoặc xa hơn, tổng thường đúng đến khoảng 14 chữ số. @fig:nyst-near cho thấy sai số đối với một elip.

::: figure fig:nyst-near {fig=n24-nyst-near width=0.8}
Sai số của tổng thường đối với thế vị ở phía trong elip của @sec:layr-opening với 32 nút. Các ô tối nhất có sai số trên $10^{-1}$, và mỗi bậc sáng hơn ứng với một hệ số 100. Các đường cong nét đứt là các elip có cùng tiêu điểm mà trên đó độ rộng $a'$ của @eq:nyst-inner-width là $.4$, $.25$ và $.1$. Dấu chữ thập là điểm $(1.9, 0)$.
:::

## Ba cách sửa

Cho $\varphi$ là mật độ thực và $u$ là thế vị lớp kép @eq:layr-opening-u của nó tại các điểm $z = x_1 + ix_2$ ở phía trong $\Gamma$. Cho số phức $n$ là pháp tuyến ngoài. Khi đó $\frac{(x - y) \cdot n}{|x - y|^2} = \operatorname{Re} \frac{n}{z - \zeta}$ với $\zeta = y_1 + iy_2$, và $n \, ds = -i \, d\zeta$. Vậy
$$ u(x) = -\operatorname{Re} \Phi(z) , \qquad \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\zeta)}{\zeta - z} \, d\zeta \approx \sum_j \frac{\varphi_j \, n_j w_j}{2\pi (\zeta_j - z)} . $$ {#eq:nyst-double-cauchy}
Mỗi cách sửa cho thế vị cũng là một cách sửa cho tích phân Cauchy, và ngược lại.

*Trừ đi một hằng số.* Cho $\zeta_0$ là một nút ở gần $z$. Theo @lem:layr-gauss, mật độ 1 có thế vị $-1$ ở phía trong. Vậy
$$ u(x) = -\varphi(\zeta_0) + \int_\Gamma \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} \, \big( \varphi(y) - \varphi(\zeta_0) \big) \, ds(y) . $$ {#eq:nyst-subtract}
Đây là @alg:plem-near. Mật độ mới nhỏ ở những chỗ nhân lớn, nên sai số được nhân với một hệ số nhỏ. Nhưng các cực điểm của nhân vẫn ở chỗ cũ, và số mũ không thay đổi. Vì vậy, trong @ex:plem-distances, sai số không giảm theo $n$ chừng nào khoảng cách giữa các nút còn lớn hơn $d$. Hệ số $e^{-2\pi d/h}$ chỉ bắt đầu có tác dụng khi $h$ nhỏ vào cỡ $d$. Khi $d = 0$, hàm dưới dấu tích phân trở nên trơn, và không cần làm gì thêm. Công thức của @alg:plem-singular cho các điểm trên đường cong lấy các nút cách điểm đó một số lẻ bước. Các số hạng lớn triệt tiêu nhau nhờ tính đối xứng, và phần còn lại là công thức với $\frac n2$ bước bằng nhau cho một hàm trơn. Vậy @thm:nyst-periodic cho tốc độ của công thức này.

*Lấy nhiều nút hơn.* Mật độ có độ rộng $a$ của nhân trên đường cong, và độ rộng này có thể lớn hơn nhiều so với độ rộng của thế vị. Vậy $N$ giá trị của $\varphi$ xác định mật độ này, và phép nội suy lượng giác cho các giá trị của mật độ tại $mN$ tham số. Sau đó ta dùng công thức với $mN$ bước. Hệ vẫn nhỏ, và chỉ tổng cuối cùng có nhiều số hạng hơn. Cách sửa này đổi số mũ từ $a'N$ thành $ma'N$, và có hiệu quả với một $m$ cố định cho mọi điểm với $d \ge \frac{5h}{m}$. Số nguyên $m$ phải tăng khi $d \to 0$.

*Khai triển quanh một điểm khác.* Hàm $\Phi$ chỉnh hình ở phía trong $\Gamma$, nên quanh mỗi điểm trong $c$, hàm này là tổng của chuỗi Taylor của nó trong một hình tròn. Ta lấy một tâm $c$ ở một khoảng cách đến $\Gamma$ an toàn cho công thức, tính một vài hệ số tại đó, và dùng chuỗi tại $z$. Các hệ số là các tích phân trên $\Gamma$ với nhân $(\zeta - c)^{-l-1}$, và @eq:nyst-double-cauchy cho
$$ a_l = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\zeta)}{(\zeta - c)^{l+1}} \, d\zeta \approx \sum_j \frac{\varphi_j \, n_j w_j}{2\pi (\zeta_j - c)^{l+1}} . $$ {#eq:nyst-local-coefficients}
Đa thức $\sum_{l \le p} a_l (z - c)^l$ là một **khai triển địa phương** của $\Phi$, và phương pháp này là **cầu phương bằng khai triển**. Phương pháp do A. Klöckner, A. Barnett, L. Greengard và M. O'Neil phát triển [@klockner2013].

```go file=examples/N24/nystrom/near.go region=local
a := make([]complex128, p+1)
for j := range phi {
    y := complex(q.X[j], q.Y[j])
    n := complex(q.NX[j], q.NY[j])
    term := n * complex(phi[j]*q.W[j]/(2*math.Pi), 0)
    for l := range a {
        term /= y - c
        a[l] += term
    }
}
return a
```

## Hai sai số của một khai triển địa phương

::: proposition prop:nyst-local-expansion (Cắt cụt và cầu phương) {lean="none: thư viện không có công thức hình thang cho hàm tuần hoàn"}
Cho $\gamma$ là một đường cong kín với tham số có chu kỳ $2\pi$, cho $\Phi$ là tích phân Cauchy của $\varphi$ ở phía trong $\Gamma$, và cho $c$ là một điểm ở phía trong. Cho $a_l$ là các số @eq:nyst-local-coefficients, và cho $a_l^N$ là các giá trị mà công thức với $N$ bước bằng nhau cho đối với chúng.

1. Giả sử $\Phi$ thác triển được thành một hàm chỉnh hình với $|\Phi| \le M$ trong hình tròn $|z - c| < R$. Cho $0 < \theta < 1$. Khi đó với $|z - c| \le \theta R$ và mỗi $p \ge 0$,
$$ \Big| \Phi(z) - \sum_{l=0}^p a_l (z - c)^l \Big| \le \frac{M \, \theta^{p+1}}{1 - \theta} . $$
2. Cho $r > 0$ và $a > 0$. Giả sử $\gamma$ và $\varphi \circ \gamma$ thác triển được thành các hàm chỉnh hình trong dải $|\operatorname{Im} \tau| < a$ với $|\varphi(\gamma(\tau)) \gamma'(\tau)| \le M'$ và $|\gamma(\tau) - c| \ge \frac r2$ trong dải này. Khi đó với $|z - c| \le r$ và mỗi $p \ge 0$,
$$ \Big| \sum_{l=0}^p (a_l^N - a_l) (z - c)^l \Big| \le \frac{2^{p+3} \, M'}{r \, (e^{aN} - 1)} . $$
:::

::: proof
1. Các hệ số $a_l$ là các hệ số Taylor của $\Phi$ tại $c$, như ta thấy khi lấy đạo hàm của tích phân Cauchy $l$ lần và chia cho $l!$. Theo ước lượng Cauchy trên các đường tròn có bán kính tiến đến $R$, ta có $|a_l| \le M R^{-l}$. Phần dư không vượt quá $\sum_{l > p} M \theta^l$.
2. Hàm dưới dấu tích phân của $a_l$ là $\frac{1}{2\pi i} \varphi(\gamma(\tau)) \gamma'(\tau) (\gamma(\tau) - c)^{-l-1}$. Trong dải, hàm này chỉnh hình và có môđun không vượt quá $\frac{M'}{2\pi} \big( \frac2r \big)^{l+1}$. Vậy @eq:nyst-periodic-bound cho $|a_l^N - a_l| \le \frac{2M'}{e^{aN} - 1} \big( \frac2r \big)^{l+1}$. Với $|z - c| \le r$, tổng không vượt quá
$$ \frac{2M'}{e^{aN} - 1} \cdot \frac1r \sum_{l=0}^p 2^{l+1} \le \frac{2M'}{r (e^{aN} - 1)} \cdot 2^{p+2} . $$
:::

Cho $r$ là khoảng cách từ $c$ đến $\Gamma$, và cho $|\gamma'| \le G$ trong dải. Khi đó $|\gamma(\tau) - \gamma(\operatorname{Re} \tau)| \le G |\operatorname{Im} \tau|$, nên phần 2 đúng với $a = \frac{r}{2G}$ nếu dải rộng đến mức đó. Đây là lý do của một khoảng cách an toàn: $aN$ tỉ lệ với $\frac rh$, và để được $D$ chữ số, $aN$ phải lớn hơn khoảng $p \log 2 + D \log 10$. Sai số thứ nhất nhỏ đi khi $p$ tăng và khi $\theta$ giảm, còn sai số thứ hai tăng theo $p$. Vậy với một $N$ cố định, có một $p$ tốt nhất, và nhiều số hạng hơn làm cho kết quả xấu đi.

Phần 1 đúng cho đến tận đường cong và cả ở bên kia đường cong. Nếu $\varphi$ và $\gamma$ có các thác triển chỉnh hình, thì $\Phi$ thác triển được từ phía trong sang một miền lớn hơn, và $R$ có thể lớn hơn khoảng cách từ $c$ đến $\Gamma$. Vậy chuỗi cũng cho giới hạn của $\Phi$ tại điểm của $\Gamma$ gần $c$ nhất.

Với một công thức cầu phương ghép trên các cung con có độ dài $h$, tâm đi theo đường cong: ứng với mỗi điểm của $\Gamma$, ta lấy một tâm ở khoảng cách $r$ tỉ lệ với $h$. Với thế vị lớp đơn của phương trình Helmholtz và công thức Gauss với $q$ nút trên mỗi cung con, Định lý 1 của [@klockner2013] chặn sai số bởi $C r^{p+1} + C' \big( \frac{h}{4r} \big)^{2q}$. Ở đây $C$ và $C'$ phụ thuộc vào mật độ, vào $p$ và vào $q$. Vậy muốn có kết quả tốt thì cần $r > \frac h4$. Với $r = \frac h2$, số hạng thứ hai không tiến đến 0 khi $h \to 0$. Số hạng này chỉ nhỏ, và ta chọn $q$ sao cho nó nằm dưới độ chính xác cần thiết. Với các đường cong giải tích và các bước bằng nhau, Định lý 11 của [@barnett2014] cho thấy rằng với lớp kép, sai số giảm theo hàm mũ. Ta không chứng minh các định lý này ở đây.

::: example ex:nyst-close (Điểm $(1.9, 0)$)
Ta lại lấy elip và dữ kiện của @sec:layr-opening. Độ rộng @eq:nyst-inner-width tại $z = 1.9$ là $.112$. Tại tâm $c = 1.6$, các số $w$ không thực, $|w|^2 = \frac13$, và độ rộng là $\frac12 \log 3 = .549$. Bảng cho các sai số $|u_N - u|$ tại $(1.9, 0)$, trong đó $u = 6.6859$.

| $N$ | 16 | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- |
| tổng thường | $2.2$ | $.32$ | $8.5 \cdot 10^{-3}$ | $6.4 \cdot 10^{-6}$ | $3.6 \cdot 10^{-12}$ |
| trừ đi hằng số | $5.2 \cdot 10^{-2}$ | $7.4 \cdot 10^{-3}$ | $2.0 \cdot 10^{-4}$ | $1.5 \cdot 10^{-7}$ | $7.7 \cdot 10^{-14}$ |
| tổng với $4N$ nút | $8.5 \cdot 10^{-3}$ | $6.4 \cdot 10^{-6}$ | $3.6 \cdot 10^{-12}$ | $< 10^{-14}$ | $< 10^{-14}$ |
| khai triển, $p = 5$ | $.81$ | $1.8 \cdot 10^{-3}$ | $5.2 \cdot 10^{-6}$ | $5.2 \cdot 10^{-6}$ | $5.2 \cdot 10^{-6}$ |
| khai triển, $p = 10$ | $1.9$ | $5.5 \cdot 10^{-2}$ | $3.5 \cdot 10^{-10}$ | $2.3 \cdot 10^{-13}$ | $2.3 \cdot 10^{-13}$ |
| khai triển, $p = 15$ | $2.2$ | $.30$ | $8.4 \cdot 10^{-5}$ | $< 10^{-14}$ | $< 10^{-14}$ |

Khi trừ đi hằng số, sai số được chia cho 43 với mọi $N$ lớn, còn tốc độ giữ nguyên. Dòng thứ ba là dòng thứ nhất với $4N$ thay cho $N$, nên phép nội suy không làm giảm độ chính xác. Trong ba dòng cuối, ta thấy cả hai sai số. Với $p = 5$, sai số cắt cụt $5.2 \cdot 10^{-6}$ còn lại với mọi $N$. Với $N = 32$ và $N = 64$, việc chuyển từ $p = 10$ sang $p = 15$ làm cho kết quả xấu đi. Tâm cách đường cong $.4$. Với $N = 128$, đó là $8h$, trong đó $h$ là khoảng cách giữa các nút ở gần $(2, 0)$, và 16 số hạng cho độ chính xác tối đa.

Cũng chuỗi này với $p = 10$ tại điểm $(2, 0)$ của đường cong có các sai số $2.5 \cdot 10^{-6}$ với $N = 64$ và $5.4 \cdot 10^{-12}$ với $N = 128$. Ở đây $u = f$ là giá trị đã cho trên đường cong.
:::

Trong thực hành, người ta dùng các cách sửa này cùng nhau. Với $4N$ giá trị nội suy, các hệ số $a_l$ chính xác đối với một tâm ở khoảng cách chừng $2.5h$, như Barnett cho biết đối với một ví dụ với $p = 10$. Phần lớn các điểm $x$ ở xa đường cong, và tại đó tổng thường với $N$ số hạng là cách tính thích hợp. Việc tính các hệ số cho nhiều tâm và việc tính các tổng tại nhiều điểm là cùng một loại bài toán, và bài toán này có một lời giải nhanh. Đó là chủ đề của mục tiếp theo.

::: check chk:nyst-close
1. Công thức của @prop:nyst-close-example cần bao nhiêu nút để được sai số $10^{-10}$ tại $|z| = .99$? Câu trả lời tại $|z| = .999$ là gì?
2. Cho $N = 100$. Tổng $S_N(z)$ của @eq:nyst-close-sum có giá trị nào tại $z = .999$, sát một nút, và có giá trị nào tại $z = .999 \, e^{i\pi/100}$, giữa hai nút?
3. Một khai triển quanh $c$ được dùng tại $z$ với $|z - c| = \frac R2$. Cần bao nhiêu số hạng để sai số cắt cụt nhỏ hơn $10^{-6} M$?
:::
