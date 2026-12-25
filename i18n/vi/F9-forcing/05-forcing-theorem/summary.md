---
title: "Tóm tắt"
source: content/F9-forcing/05-forcing-theorem/summary.md
source_hash: "cbdc7ebf"
translator: agent
reviewed_by: ""
---

- Một $\mathbb{P}$-tên là một tập các cặp $(\sigma, p)$ gồm một tên và một điều kiện (@def:fnam-name). Giá trị $\tau_G$ của nó là tập các $\sigma_G$ có một mục $(\sigma, p)$ với $p \in G$ (@def:fnam-value).
- Tập $M[G]$ gồm giá trị của các tên trong $M$. Nó đếm được và bắc cầu, có cùng các số thứ tự với $M$, và là mô hình bắc cầu nhỏ nhất của ZF chứa $G$ và nhận $M$ làm tập con (@thm:fnam-extension).
- Ký hiệu $p \Vdash \varphi$ nghĩa là $\varphi$ đúng trong $M[G]$ với mỗi bộ lọc generic $G$ thỏa mãn $p \in G$ (@def:fnam-forces). Quan hệ $\Vdash^*$ chỉ nói về các tên và các điều kiện (@def:fnam-star).
- Điều gì đúng với một tập điều kiện trù mật dưới $p$ thì đúng với $p$, và mỗi điều kiện có một mở rộng quyết định $\varphi$ (@lem:fnam-star-rules, @cor:fnam-rules).
- Định lý forcing: điều gì đúng trong $M[G]$ thì được một $p \in G$ nào đó cưỡng bức (@thm:fnam-truth), và với mỗi công thức, quan hệ $\Vdash$ định nghĩa được trong $M$ (@thm:fnam-definability).
- Mở rộng $M[G]$ là một mô hình của ZFC. Với mỗi danh sách hữu hạn các tiên đề trong $M[G]$, chỉ cần một danh sách hữu hạn trong $M$ (@thm:fnam-zfc). Một phép nhúng trù mật không làm thay đổi các mở rộng (@prop:fnam-dense-embedding).
- Có thể dán các tên trên một phản xích (@lem:fnam-mixing). Vì vậy một phát biểu tồn tại được cưỡng bức có một tên làm nhân chứng (@lem:fnam-maximum), và mỗi tập con của $A \in M$ trong $M[G]$ có một tên đẹp (@prop:fnam-nice-names).
- Một lập luận forcing chứng minh rằng: nếu ZFC phi mâu thuẫn, thì ZFC cùng với $\psi$ phi mâu thuẫn. Lập luận này không cần mô hình nào của ZFC (@thm:fnam-consistency).
- Các điều kiện cưỡng bức $\varphi$ tạo thành một phần tử $\lVert \varphi \rVert$ của bổ sung đầy đủ, và các ký hiệu logic trở thành các phép toán của đại số (@def:fnam-boolean-value, @prop:fnam-boolean-rules).
- Với các poset hữu hạn, các tên hữu hạn và các công thức bị chặn, một chương trình tính được các giá trị và quan hệ cưỡng bức (@alg:fnam-evaluate, @alg:fnam-force).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M^{\mathbb{P}}$ | lớp các $\mathbb{P}$-tên trong $M$ | @sec:fnam-names |
| $\operatorname{level}(\tau)$ | số bước của phép đệ quy cho tên $\tau$, là một số thứ tự | @sec:fnam-names |
| $\tau_G$ | giá trị của tên $\tau$ đối với bộ lọc $G$ | @sec:fnam-names |
| $M[G]$ | mở rộng generic của $M$ bởi $G$ | @sec:fnam-names |
| $\check{x}$ | tên chính tắc của $x$ | @sec:fnam-names |
| $\dot{G}$ | tên của bộ lọc generic | @sec:fnam-names |
| $\operatorname{up}(\sigma, \tau)$, $\operatorname{op}(\sigma, \tau)$ | các tên cho cặp và cặp có thứ tự của các giá trị | @sec:fnam-names |
| $p \Vdash \varphi$ | điều kiện $p$ cưỡng bức $\varphi$ | @sec:fnam-forcing |
| $p \Vdash^* \varphi$ | quan hệ được định nghĩa trong $M$ chỉ bằng các tên và các điều kiện | @sec:fnam-star |
| $\lVert \varphi \rVert$ | giá trị Boole của $\varphi$ | @sec:fnam-metatheory |
