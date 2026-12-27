---
title: "Tóm tắt"
source: content/N15-several-complex-variables/04-pseudoconvexity/summary.md
source_hash: "32094a60"
translator: agent
reviewed_by: ""
---

- Một hàm điều hòa dưới là nửa liên tục trên, và giá trị của hàm tại mỗi điểm không vượt quá trung bình trên các đường tròn nhỏ. Khi đó bất đẳng thức đúng với mọi đĩa đóng trong tập mở, và các trung bình tăng theo bán kính (@prop:plsh-subharmonic).
- Bổ đề Hartogs làm cho một giới hạn trên trở thành đều trên các tập compact (@lem:plsh-hartogs). Nhờ bổ đề này, một hàm chỉnh hình theo từng biến là chỉnh hình (@thm:plsh-separate).
- Một hàm là đa điều hòa dưới nếu hàm đó điều hòa dưới trên mỗi đường thẳng phức. Đối với một hàm thuộc lớp $C^2$, tính chất này có nghĩa là dạng Levi $\ge 0$ (@prop:plsh-levi-form).
- Phép lấy giá trị lớn nhất, giới hạn giảm dần, các hàm lồi tăng và các ánh xạ chỉnh hình giữ tính chất này. Các hàm đã làm trơn xấp xỉ từ phía trên (@prop:plsh-calculus), và ta có thể dán các hàm (@lem:plsh-glue).
- Một tập mở là giả lồi nếu trên tập đó có một hàm vét cạn đa điều hòa dưới liên tục. Hàm $-\log d_\Omega$, bao của các tập compact và nguyên lý liên tục cho các đĩa cho ta cùng một lớp tập hợp (@thm:plsh-pseudoconvex).
- Tính giả lồi là một tính chất địa phương của biên (@cor:plsh-local). Tính chất này được giữ với các thành phần, giao, hợp tăng, nghịch ảnh và tập mức dưới (@prop:plsh-operations).
- Mỗi miền chỉnh hình đều giả lồi (@thm:plsh-holomorphy).
- Một miền giả lồi có một hàm vét cạn trơn, đa điều hòa dưới ngặt, tách một tập compact với phần ngoài của một lân cận của bao của tập đó (@thm:plsh-exhaustion).
- Đối với một biên thuộc lớp $C^2$, tính giả lồi là điều kiện Levi trên các vectơ tiếp xúc phức (@thm:plsh-levi). Ở gần một điểm giả lồi mạnh, miền là lồi trong các tọa độ chỉnh hình thích hợp (@prop:plsh-narasimhan).
- Một miền ống trên một tập mở liên thông là giả lồi khi và chỉ khi tập mở đó lồi (@thm:plsh-tube). Một miền Hartogs là giả lồi khi và chỉ khi đáy của miền là tập giả lồi và hàm tương ứng là đa điều hòa dưới (@prop:plsh-hartogs-domain).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M_v(a, r)$ | trung bình của $v$ trên đường tròn tâm $a$ bán kính $r$ | @sec:plsh-subharmonic |
| $v_\varepsilon$, $\kappa$ | hàm đã làm trơn và hàm làm trơn | @sec:plsh-subharmonic |
| $\operatorname{PSH}(\Omega)$ | tập các hàm đa điều hòa dưới trên $\Omega$ | @sec:plsh-functions |
| $v_{j \bar k}$ | đạo hàm $\partial_j \bar\partial_k v$ | @sec:plsh-functions |
| $L_v(z; w)$ | dạng Levi của $v$ tại điểm $z$ và vectơ $w$ | @sec:plsh-functions |
| $d_\Omega(z)$ | khoảng cách từ $z$ đến phần bù của $\Omega$ | @sec:plsh-pseudoconvex |
| $\hat K_\Omega^{\mathrm{psh}}$ | bao đa điều hòa dưới của $K$ trong $\Omega$ | @sec:plsh-pseudoconvex |
| $\varphi_t$ | một họ liên tục các đĩa | @sec:plsh-pseudoconvex |
| $\rho$, $\rho_j$ | một hàm xác định của biên, và $\partial_j \rho$ | @sec:plsh-levi |
| $s(z)$ | khoảng cách có dấu đến biên | @sec:plsh-levi |
| $T_\omega$ | miền ống trên $\omega \subseteq \mathbb{R}^n$ | @sec:plsh-tubes |
| $G_v$ | miền Hartogs của hàm $v$ trên $G$ | @sec:plsh-tubes |
