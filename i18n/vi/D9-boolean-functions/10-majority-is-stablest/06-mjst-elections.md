---
title: "Các cuộc bầu cử"
source: content/D9-boolean-functions/10-majority-is-stablest/06-mjst-elections.md
source_hash: "048c1530"
translator: agent
reviewed_by: ""
---

Bây giờ ta trả lời các câu hỏi về bỏ phiếu của Chương 4 và của phần mở đầu cuốn sách. Một quy tắc $f \colon \{-1, 1\}^n \to \{-1, 1\}$ biến các phiếu thành một kết quả, và $\operatorname{Inf}_i[f]$ là xác suất để phiếu của $i$ quyết định kết quả đó.

## Ba ứng viên

Trong mô hình văn hóa vô tư, mỗi người bỏ phiếu xếp ba ứng viên theo một trong sáu thứ tự, theo phân phối đều và một cách độc lập. Quy tắc $f$ quyết định mỗi cặp trong ba cặp, và kết quả là hợp lý khi nó là một thứ tự xếp hạng.

::: corollary cor:mjst-condorcet (Hàm đa số là quy tắc hợp lý nhất) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Với mỗi $\eta > 0$, có một $\delta > 0$ có tính chất sau. Cho $n \ge 1$, và cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ có $\operatorname{Inf}_i[f] \le \delta$ với $i = 1, \dots, n$. Cho $f$ quyết định mỗi cặp trong ba cặp trong mô hình văn hóa vô tư. Khi đó
$$ \Pr[\text{hợp lý}] \le \frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3} + \eta . $$
:::

::: proof
Theo @thm:nstb-kalai, $\Pr[\text{hợp lý}] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f]$. Ở đây $C'_{-1/3} = 9 + 3/(2/3) = \frac{27}{2}$. Chọn $\varepsilon \in (0, e^{-e}]$ sao cho $\frac{81}{2} \psi(\varepsilon) \le \eta$, và đặt $\delta = 4 \varepsilon$. Khi đó $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le \operatorname{Inf}_i[f] \le 4 \varepsilon$. Phần 2 của @cor:mjst-negative với $\rho = -\frac{1}{3}$ cho $\operatorname{Stab}_{-1/3}[f] \ge -\frac{2}{\pi} \arcsin \frac{1}{3} - 54 \, \psi(\varepsilon)$, vì $\arcsin$ là hàm lẻ. Thay cận này vào công thức Kalai.
:::

Theo @cor:nstb-guilbaud, hàm đa số của $n$ người bỏ phiếu đạt cận $0.91226$ trong giới hạn, và các độ ảnh hưởng của nó có cỡ $1/\sqrt{n}$. Vậy không thể hạ cận này xuống. Hệ quả không cần tính công bằng bên trong một cặp, và chứng minh của nó chỉ cần các độ ảnh hưởng bậc thấp. @cor:nstb-alike cho $0.91925$ với các quy tắc có các hệ số bằng nhau ở mức $1$. Khi các độ ảnh hưởng nhỏ, khoảng cách $0.007$ này biến mất.

## Chiếc máy đọc các phiếu

Trở lại chiếc máy của @sec:mjst-opening, với $\rho = \frac{1}{2}$ và xác suất @eq:mjst-agree để các kết quả trùng nhau. Cho $f$ cân bằng với mọi $\operatorname{Inf}_i[f] \le 4 \varepsilon$, trong đó $0 < \varepsilon \le e^{-e}$. Khi đó $F = \frac{1}{2}(1 + f)$ có trung bình $\frac{1}{2}$ và có mọi độ ảnh hưởng không quá $\varepsilon$. Theo @thm:mjst-majority-stablest và phần 3 của @prop:mjst-lambda, với $C_{1/2} = 15$,
$$ \operatorname{Stab}_{1/2}[f] = 4 \operatorname{Stab}_{1/2}[F] - 1 \le 4 \Lambda_{1/2}(\tfrac{1}{2}, \tfrac{1}{2}) - 1 + 60 \, \psi(\varepsilon) = \tfrac{1}{3} + 60 \, \psi(\varepsilon) . $$
Vậy các kết quả trùng nhau với xác suất không quá $\frac{2}{3} + 30 \psi(\varepsilon)$. Xác suất này nhỏ hơn $0.7$ khi $\psi(\varepsilon) < \frac{1}{900}$. Hàm độc tài đạt $0.75$, nhưng người bỏ phiếu duy nhất của nó quyết định mọi kết quả.

## Nhiều hơn hai ứng viên trong một lần bỏ phiếu

Cho mỗi người bỏ phiếu chọn một trong $k \ge 3$ ứng viên. Khot, Kindler, Mossel và O'Donnell đưa ra giả thuyết rằng quy tắc đa số tương đối là ổn định nhất trong các quy tắc có độ ảnh hưởng nhỏ mà trong đó mỗi ứng viên thắng với xác suất $1/k$. Trong không gian Gauss, giả thuyết này nói rằng $k$ nón trên một đơn hình đều tạo thành phân hoạch ổn định nhất thành $k$ phần có độ đo bằng nhau. Ta nêu các kết quả kèm ngày tháng mà không kiểm tra chứng minh của chúng. Năm 2016, Heilman, Mossel và Neeman chỉ ra rằng các nón không phải là tốt nhất khi các độ đo không bằng nhau, với mỗi $k \ge 3$ và $\rho \ne 0$ [@heilmanmosselneeman2016]. Một bản thảo của Heilman, sửa lại ngày 9 tháng 8 năm 2023, tuyên bố chứng minh giả thuyết với $k = 3$ và $-\frac{1}{43} < \rho < \frac{1}{10}$ [@heilman2023]. Bản thảo ngày 31 tháng 7 năm 2026 của ông tuyên bố chứng minh giả thuyết với $k = 3$ và $-\frac{1}{2} \le \rho \le \frac{2}{5}$ [@heilman2026]. Một bản thảo của Lu ngày 18 tháng 12 năm 2026 tuyên bố rằng với mỗi $\rho \in (0, 1)$, các nón không phải là tốt nhất khi $k$ lớn [@lu2026a]. Đến ngày 29 tháng 12 năm 2026, chúng tôi không biết bản thảo nào trong số này đã được bình duyệt.

::: check chk:mjst-elections

Một chiếc máy đọc đúng mỗi phiếu với xác suất $0.9$. Hãy tìm $\rho$, và giới hạn với $\mathrm{Maj}_n$ của xác suất @eq:mjst-agree để các kết quả trùng nhau.
:::
