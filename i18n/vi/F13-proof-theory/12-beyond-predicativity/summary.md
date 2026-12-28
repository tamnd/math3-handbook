---
title: "Tóm tắt"
source: content/F13-proof-theory/12-beyond-predicativity/summary.md
source_hash: "7804ebae"
translator: agent
reviewed_by: ""
---

- Một toán tử đơn điệu có một điểm bất động nhỏ nhất. Đó là hợp của các giai đoạn, và cũng là giao của mọi tập đóng (@prop:impd-stages). Cách nhìn thứ hai không có tính vị từ.
- Lý thuyết $\mathsf{ID}_1$ có một ký hiệu cho mỗi điểm bất động của một công thức dương. Lược đồ cho phần đạt tới được là quy nạp siêu hạn cho mọi công thức (@def:impd-id1).
- Giá trị $\psi(\alpha)$ là số thứ tự đầu tiên mà ta không dựng được bằng $\Omega$, các tổng, các lũy thừa của $\omega$, và $\psi(\xi)$ với những $\xi < \alpha$ đã dựng được (@def:impd-psi). Nó luôn đếm được.
- Hàm $\psi$ đếm các số epsilon, sau đó cứ mỗi $\Omega$ thì đếm một giá trị của $\varphi_2$, cứ mỗi $\Omega^2$ thì đếm một giá trị của $\varphi_3$, và cứ thế tiếp tục. Ta có $\psi(\Omega^{\Omega}) = \Gamma_0$ (@thm:impd-psi-values).
- Các cái tên tạo thành một thứ tự đệ quy nguyên thủy (@thm:impd-notation). Một chương trình không cần đến số thứ tự không đếm được nào (@alg:impd-compare).
- Lý thuyết $\mathsf{ID}_1$ chứng minh quy nạp siêu hạn đến mỗi số thứ tự dưới $\psi(\varepsilon_{\Omega + 1})$, với các bước nhảy ở trên $\Omega$ và phần đạt tới được ở dưới (@thm:impd-lower).
- Nó không chứng minh được nhiều hơn, vì các phép suy dẫn của công thức dương thu gọn được xuống các chiều cao đếm được (@thm:impd-collapsing và @thm:impd-upper, không được chứng minh ở đây).
- Lý thuyết $\Pi^1_1\text{-}\mathsf{CA}_0$ có mọi phép lặp hữu hạn của những định nghĩa như vậy (@thm:impd-pi11, không được chứng minh ở đây). Nó không chứng minh định lý của Friedman về các cây với các khe hở.
- Một số thứ tự đo một mặt của một lý thuyết. Đối với số học bậc hai đầy đủ, chỉ có những tuyên bố trong các bản thảo (@sec:impd-table).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I^{< \alpha}$ | hợp của các giai đoạn $I^{\beta}$ với $\beta < \alpha$ | @sec:impd-inductive |
| $I_A$, $\mathsf{ID}_1$ | ký hiệu của điểm bất động nhỏ nhất của $A$, lý thuyết có các ký hiệu này | @sec:impd-inductive |
| $\Omega$ | số thứ tự không đếm được đầu tiên; trong các ký hiệu số thứ tự, nó là một ký hiệu | @sec:impd-collapsing |
| $C(\alpha)$, $\psi(\alpha)$ | tập các số thứ tự dựng được đối với $\alpha$, số thứ tự nhỏ nhất không thuộc tập này | @sec:impd-collapsing |
| $D_{\zeta}$ | những gì $\Omega$ và các số thứ tự dưới $\zeta$ cho ta bằng các tổng và các lũy thừa | @sec:impd-collapsing |
| $E_{\gamma}$ | lớp các $\varepsilon_{\beta}$ đóng dưới $\varphi_{1 + \delta}$ với $\delta < \gamma$ | @sec:impd-collapsing |
| $K(a)$ | tập các số hạng ngoài cùng $\psi(b)$ của $a$ | @sec:impd-notation |
| $W$, $M$ | phần đạt tới được của các ký hiệu số thứ tự dưới $\Omega$, các ký hiệu số thứ tự có mọi số hạng ngoài cùng $\psi(b)$ thuộc $W$ | @sec:impd-lower |
| $\mathcal{H} \vdash^{\alpha}_{\rho} \Gamma$ | phép suy dẫn được kiểm soát bởi một toán tử | @sec:impd-upper |
| $S \trianglelefteq T$ | $S$ nhúng được vào $T$ với điều kiện về khe hở | @sec:impd-pi11 |
