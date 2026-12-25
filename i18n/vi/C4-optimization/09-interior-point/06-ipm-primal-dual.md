---
title: "Các phương pháp gốc-đối ngẫu trong thực hành"
source: content/C4-optimization/09-interior-point/06-ipm-primal-dual.md
source_hash: "9407e11f"
translator: agent
reviewed_by: ""
---

Phương pháp bước ngắn cần một điểm xuất phát gần đường trung tâm, và các bước của nó ngắn. Các phương pháp được dùng trong thực tế bỏ cả hai đòi hỏi này. Một **phương pháp điểm trong gốc-đối ngẫu** di chuyển $x$, $y$ và $s$ cùng nhau bằng các bước Newton trên các phương trình @eq:ipm-relaxed-kkt, giữ $x > 0$ và $s > 0$, và chọn mục tiêu $\sigma \mu$ cùng độ dài bước ở mỗi bước. Phiên bản của S. Mehrotra [@mehrotra1992] là nền tảng của hầu hết các chương trình cho quy hoạch tuyến tính.

## Xuất phát từ một điểm không chấp nhận được

Hai hàng đầu của @eq:ipm-newton-system là tuyến tính, nên phương pháp Newton giải chúng trong một bước trọn. Một bước ngắn hơn giải một phần của chúng. Nếu $x_+ = x + \alpha_p \Delta x$ thì
$$ r_p^+ = b - A x - \alpha_p A \Delta x = (1 - \alpha_p) \, r_p , $$
và theo cùng cách đó $r_d^+ = (1 - \alpha_d) r_d$ khi $y$ và $s$ di chuyển với bước $\alpha_d$. Vậy phương pháp có thể xuất phát tại bất kỳ $x > 0$, $s > 0$ nào, chẳng hạn $x = s = e$ và $y = 0$. Các phần dư giảm theo các hệ số $1 - \alpha_p$ và $1 - \alpha_d$, và chúng triệt tiêu sau bước trọn đầu tiên. Bước $\alpha_p$ cho $x$ và bước $\alpha_d$ cho $(y, s)$ có thể khác nhau.

## Phương pháp dự báo-hiệu chỉnh

Tại một điểm $(x, y, s)$, bước afin là nghiệm của @eq:ipm-newton-system với $\sigma = 0$. Nó nhắm tới nghiệm của quy hoạch tuyến tính, và việc nó có thể đi xa tới đâu cho biết $\mu$ có thể giảm bao nhiêu trong bước này. Nếu nó có thể đi xa thì ta chọn mục tiêu nhỏ. Bước afin trọn cho các tích $(x_j + \Delta x_j^a)(s_j + \Delta s_j^a) = \Delta x_j^a \Delta s_j^a$, chứ không phải $0$, và bước hiệu chỉnh loại bỏ số hạng bậc hai này.

::: algorithm alg:ipm-primal-dual (Phương pháp dự báo-hiệu chỉnh của Mehrotra) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $A$, $b$, $c$, một điểm với $x > 0$ và $s > 0$, và một dung sai $\varepsilon > 0$.
1. lặp lại:
2. | tính $r_p$, $r_d$ và $\mu = \langle x, s \rangle / n$; dừng nếu $\mu$, $\lVert r_p \rVert$ và $\lVert r_d \rVert$ nhỏ hơn $\varepsilon$, tương đối so với $b$ và $c$
3. | dự báo: giải @eq:ipm-newton-system với $r_c = -XSe$ để được bước afin $(\Delta x^a, \Delta y^a, \Delta s^a)$
4. | cho $\alpha_p^a$ và $\alpha_d^a$ là các bước lớn nhất không quá $1$ sao cho $x + \alpha_p^a \Delta x^a \ge 0$ và $s + \alpha_d^a \Delta s^a \ge 0$
5. | đặt $\mu_a = \langle x + \alpha_p^a \Delta x^a, s + \alpha_d^a \Delta s^a \rangle / n$ và $\sigma = (\mu_a / \mu)^3$
6. | hiệu chỉnh: giải @eq:ipm-newton-system với cùng ma trận và $r_c = \sigma \mu e - XSe - \Delta X^a \Delta S^a e$
7. | đặt $\alpha_p$ và $\alpha_d$ bằng số nhỏ hơn giữa $1$ và $0.99$ lần bước tới biên của $x \ge 0$ và của $s \ge 0$
8. | đặt $x = x + \alpha_p \Delta x$ và $(y, s) = (y, s) + \alpha_d (\Delta y, \Delta s)$
:::

Hai lần giải dùng chung một ma trận. Ở dạng của mục Liên hệ ở cuối chương này, đó là ma trận $A D A^{\mathsf T}$ với $D = XS^{-1}$, và phân tích Cholesky của nó là chi phí chính của một bước. Lần giải thứ hai chỉ tốn hai lần giải hệ tam giác. Lũy thừa ba trong $\sigma = (\mu_a/\mu)^3$ là một quy tắc tìm ra bằng thực nghiệm, và nó hoạt động tốt trên một phạm vi rộng các bài toán [@mehrotra1992]. Hàm `PrimalDual` trong `examples/C4/interior/` có bước

```go file=examples/C4/interior/primaldual.go region=mehrotra
rc := make([]float64, n)
for j := range rc {
    rc[j] = -x[j] * s[j]
}
L := Factor(lp.A, x, s)                        // one factorization for both solves
ax, _, as := Newton(lp.A, L, x, s, rp, rd, rc) // the affine step
ap, ad := maxStep(x, ax), maxStep(s, as)
muAff := convex.Dot(step(x, ap, ax), step(s, ad, as)) / float64(n)
sigma := math.Pow(muAff/mu, 3) // the centering parameter
for j := range rc {
    rc[j] = sigma*mu - x[j]*s[j] - ax[j]*as[j]
}
dx, dy, ds := Newton(lp.A, L, x, s, rp, rd, rc) // the corrector step
ap = math.Min(1, 0.99*maxStep2(x, dx))
ad = math.Min(1, 0.99*maxStep2(s, ds))
x, y, s = step(x, ap, dx), step(y, ad, dy), step(s, ad, ds)
```

Ở đây `maxStep` cho bước lớn nhất không quá $1$, và `maxStep2` cho bước lớn nhất không có giới hạn trên.

## Các lần chạy

Trên bài toán khẩu phần của Chương 5 ở dạng chuẩn, với $n = 5$ và điểm xuất phát $x = s = e$, $y = 0$, các độ đo đối ngẫu là
$$ \mu_0, \dots, \mu_6 = 1, \ 0.332, \ 4.89 \cdot 10^{-3}, \ 4.89 \cdot 10^{-5}, \ 4.89 \cdot 10^{-7}, \ 4.89 \cdot 10^{-9}, \ 4.89 \cdot 10^{-11} . $$
Hai thành phần đầu của $x$ đi từ $(1, 1)$ tới $(0.963, 1.940)$ rồi tới $(0.998, 2.0016)$, và khe $\langle c, x \rangle - \langle b, y \rangle$ ở cuối là $2.6 \cdot 10^{-10}$. Các nhân tử $y$ tiến tới $(1, 1, 0)$, nghiệm đối ngẫu của Chương 5 (`TestDiet`). Từ bước thứ ba trở đi, $\mu$ giảm theo hệ số $100$ ở mỗi bước. Đây là tác dụng của bước $0.99$ tới biên: bước này gần với bước afin, vốn sẽ làm $\mu$ gần như bằng không, và còn lại hệ số $0.01$.

Trên $100$ bài toán ngẫu nhiên với $5$ hàng và $10$ cột, phương pháp đi từ $8$ đến $14$ bước. Các giá trị tối ưu của nó khớp với các giá trị của phương pháp đơn hình chính xác của Chương 5 với sai số tương đối dưới $10^{-8}$ (`TestRandomLPs`). @fig:ipm-counts cho thấy số bước tăng như thế nào theo kích thước.

::: figure fig:ipm-counts {fig=c4-ipm-counts width=0.8}
Số bước trung bình của phương pháp Mehrotra trên $10$ quy hoạch tuyến tính ngẫu nhiên với $m$ hàng và $2m$ cột, với $m = 10$, $20$, $50$, $100$, $200$ và $400$: $9.8$, $11.7$, $13.2$, $14.2$, $15.4$ và $16.5$. Đường cong xám $9.8 \sqrt{m/10}$ có dạng của cận trong @thm:ipm-short-step và đạt $62$ tại $m = 400$.
:::

Số bước tăng chậm, khoảng như lôgarit của kích thước, thấp hơn nhiều so với $\sqrt n$ của cận. Không có cận nào như vậy được chứng minh cho phương pháp ở dạng trên, và lý thuyết của nó cần các biện pháp bảo vệ mà các chương trình hiếm khi dùng [@wright1997]. Phương pháp trả về một điểm gần mặt tối ưu, chứ không phải một đỉnh. Khi cần một đỉnh, một vài phép xoay của phương pháp đơn hình hoàn tất công việc.

Khi N. Karmarkar công bố một phương pháp loại này năm 1984 [@karmarkar1984], với một cận đa thức theo kích thước của bài toán, phương pháp đơn hình đã là phương pháp thực hành tiêu chuẩn từ năm 1947. Trong thập kỷ tiếp theo, các phương pháp gốc-đối ngẫu loại trên đã trở nên cạnh tranh được với phương pháp đơn hình trên các bài toán lớn.

::: check chk:ipm-primal-dual
Với bài toán "cực tiểu hóa $x_1 + 2 x_2$ với ràng buộc $x_1 + x_2 = 1$, $x \ge 0$" từ $x = s = e$ và $y = 0$, tính $r_p$ và $r_d$ và bước afin. Chứng minh rằng bước afin trọn rơi đúng vào nghiệm, và tìm $\sigma$. Khi đó bước 7 của @alg:ipm-primal-dual làm gì?
:::
