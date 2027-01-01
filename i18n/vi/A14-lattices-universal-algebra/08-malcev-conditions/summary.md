---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/summary.md
source_hash: "fc0fc6e4"
translator: agent
reviewed_by: ""
---

- Hai quan hệ tương đương giao hoán với nhau khi và chỉ khi tích của chúng là hội của chúng (@prop:mlc-join). Các quan hệ giao hoán với nhau lập thành một dàn môđula, nên các đại số có tương đẳng giao hoán có dàn tương đẳng môđula (@thm:mlc-permutable-modular, @cor:mlc-cp-modular).
- Định lý Mal'cev: một đa tạp các đại số có tương đẳng giao hoán khi và chỉ khi đại số tự do trên ba phần tử sinh của nó có tương đẳng giao hoán. Điều này xảy ra khi và chỉ khi đa tạp đó có một hạng thức $p$ với $p(x, x, y) \approx y$ và $p(x, y, y) \approx x$ (@thm:mlc-malcev).
- Các nhóm có hạng thức Mal'cev $xy^{-1}z$, còn các vành và các môđun có $x - y + z$ (@ex:mlc-groups-rings). Các đại số Boole có một hạng thức dàn có dùng phần bù (@ex:mlc-boolean), và các tựa nhóm có một hạng thức theo các phép chia (@prop:mlc-quasigroup, @ex:mlc-latin).
- Hagemann và Mitschke: một đa tạp các đại số là $n$-giao hoán khi và chỉ khi nó có các hạng thức $p_0 = x, p_1, \dots, p_n = z$ với $p_i(x, x, y) \approx p_{i+1}(x, y, y)$ (@thm:mlc-hagemann-mitschke). Các đại số kéo theo là $3$-giao hoán và không có tương đẳng giao hoán (@ex:mlc-implication).
- Một điều kiện Mal'cev là một dãy các tập đồng nhất thức ngày càng yếu hơn cho các ký hiệu mới (@def:mlc-condition). Một đa tạp thỏa mãn một điều kiện mạnh khi và chỉ khi các đồng nhất thức đúng trong đại số tự do của nó với ít nhất một cách chọn các hạng thức. Với $\mathsf{V}(A)$ và $A$ hữu hạn, đây là một phép kiểm tra hữu hạn (@prop:mlc-condition-satisfied, @ex:mlc-test).
- Các hạng thức Day đặc trưng cho các đa tạp có tương đẳng môđula (@def:mlc-day-terms, @thm:mlc-day). Chứng minh dùng bổ đề dịch chuyển (@prop:mlc-shifting).
- Một đại số là abel khi nó thỏa mãn điều kiện hạng thức. Một nhóm là abel theo nghĩa này khi và chỉ khi phép nhân của nó giao hoán. Mỗi đại số afin là abel, và định lý Herrmann cho chiều ngược lại trong các đa tạp có tương đẳng môđula (@thm:mlc-herrmann).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta \circ \varphi$ | tích quan hệ: $a \mathrel{\theta} b \mathrel{\varphi} c$ với ít nhất một $b$ | @sec:mlc-permuting |
| $x \backslash y$ | phép chia trái của một tựa nhóm, tức là phần tử $z$ duy nhất với $xz = y$ | @sec:mlc-malcev |
| $x / y$ | phép chia phải của một tựa nhóm, tức là phần tử $w$ duy nhất với $wy = x$ | @sec:mlc-malcev |
| $\theta \circ_n \varphi$ | tích của $n$ thừa số luân phiên giữa $\theta$ và $\varphi$, bắt đầu bằng $\theta$ | @sec:mlc-n-permutable |
| $\mathbf{2}_\to$ | đại số kéo theo $(\{0, 1\}, \to)$ | @sec:mlc-n-permutable |
| $a \to b$ | phép kéo theo $a' \vee b$ trên $\{0, 1\}$ | @sec:mlc-n-permutable |
| $s^{*}$ | hạng thức nhận được từ $s$ khi ta đặt hạng thức $t_j$ vào chỗ của mỗi ký hiệu $f_j$ | @sec:mlc-conditions |
