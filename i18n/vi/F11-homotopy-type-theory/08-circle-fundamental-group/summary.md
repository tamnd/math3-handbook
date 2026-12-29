---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/summary.md
source_hash: "1a4d76d8"
translator: agent
reviewed_by: ""
---

- Nhóm đồng luân thứ $k$ của một kiểu có điểm gốc là phép chặt cụt tập hợp của kiểu các vòng lặp $k$ lần của nó (@def:scir-homotopy-group). Nó là một nhóm, giao hoán với $k \ge 2$, và một ánh xạ bảo toàn điểm gốc cho một đồng cấu, với hợp thành đi tới hợp thành (@lem:scir-loop-shift, @prop:scir-groups). Phép chặt cụt là cần thiết, vì chính kiểu các vòng có thể có các đường bậc cao (@pit:scir-truncate). Các nhóm ở trên bậc của một $n$-kiểu đều tầm thường, và các nhóm cho tới bậc của một kiểu $n$-liên thông cũng vậy (@prop:scir-vanishing).
- Các lũy thừa $p^z$ của một vòng tuân theo các luật của số mũ (@eq:scir-powers, @lem:scir-powers).
- Phủ phổ dụng $\mathrm{code}$ là họ trên đường tròn với thớ $\mathbb{Z}$ và phép vận chuyển $\mathrm{succ}$ dọc theo $\mathrm{loop}$ (@def:scir-cover). Không gian toàn phần của nó co rút được (@prop:scir-cover-contractible). Phép đổi chỗ trên $\mathbf{2}$ thì cho một không gian toàn phần là một đường tròn (@ex:scir-double).
- Các vòng của đường tròn là các số nguyên: $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$, với $\mathrm{loop}^z$ ứng với $z$ (@thm:scir-loops). Vậy $\pi_1(S^1) \cong \mathbb{Z}$ dưới dạng các nhóm, và các nhóm đồng luân bậc cao của đường tròn đều tầm thường (@cor:scir-circle-groups).
- Số vòng quấn của một vòng là mã của nó. Nó đưa một tích của các vòng tới một tổng, và đưa một từ theo $\mathrm{loop}$ và $\mathrm{loop}^{-1}$ tới điểm cuối của chuyến đi tương ứng (@def:scir-winding, @prop:scir-winding). Nó được định nghĩa trên các đường và không cần thương nào, vì các vòng của đường tròn tạo thành một tập hợp (@pit:scir-wind-classes).
- Mỗi điểm của đường tròn có các vòng tương đương với $\mathbb{Z}$, nhưng không phải nhờ một họ đường duy nhất (@lem:scir-loops-everywhere, @pit:scir-conjugation). Một ánh xạ từ đường tròn tới chính nó là một điểm cùng với một bậc (@thm:scir-self-maps), và các lớp ánh xạ là các số nguyên (@cor:scir-classes).
- Các vòng của một bó đường tròn trên một kiểu có đẳng thức quyết định được là các từ rút gọn, và nhóm cơ bản của nó là nhóm tự do (@thm:scir-bouquet). Cũng chứng minh đó với $A \equiv \mathbf{1}$ cho lại các số nguyên.
- Chứng minh có cùng hình dạng với chứng minh bằng không gian phủ trong G5. Với một tập hợp $A$ bất kỳ, nhóm cơ bản của bó đường tròn vẫn là nhóm tự do. Cuốn sách năm 2013 ghi lại câu hỏi liệu khi đó bó đường tròn có là một $1$-kiểu hay không như một bài toán mở. Một bản thảo, chưa được bình duyệt tính tới tháng 12 năm 2026, đưa ra một câu trả lời khẳng định (@sec:scir-bouquet, @sec:scir-classical).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda_n(A, a)$ | đường từ $\Omega^{n+1}(A, a)$ tới $\Omega(\Omega^n(A, a))$ trong kiểu của các kiểu có điểm gốc | @sec:scir-homotopy-groups |
| $\pi_k(A, a)$ | nhóm đồng luân thứ $k$ của một kiểu có điểm gốc, tức là phép chặt cụt tập hợp của $\Omega^k(A, a)$ | @sec:scir-homotopy-groups |
| $p^z$ | lũy thừa của một vòng $p$ với số mũ là một số nguyên $z$ | @sec:scir-homotopy-groups |
| $z + w$ | tổng của hai số nguyên, bằng đệ quy theo $w$ | @sec:scir-homotopy-groups |
| $\mathrm{code}$ | phủ phổ dụng của đường tròn, tức là họ $P_{(\mathbb{Z}, \mathrm{succ})}$ | @sec:scir-cover |
| $\tau(z)$, $\tau'(z)$ | các đường từ một phép vận chuyển trong $\mathrm{code}$ dọc theo $\mathrm{loop}$ hoặc $\mathrm{loop}^{-1}$ tới $\mathrm{succ}(z)$ hoặc $\mathrm{pred}(z)$ | @sec:scir-cover |
| $\mathrm{encode}$, $\mathrm{decode}$ | các ánh xạ giữa $\mathrm{base} = x$ và $\mathrm{code}(x)$ | @sec:scir-encode |
| $\mathrm{wind}(p)$ | số vòng quấn của một vòng $p$ của đường tròn | @sec:scir-winding |
| $\varphi_x$ | tương đương từ $x = x$ tới $\mathbb{Z}$ tại một điểm $x$ của đường tròn | @sec:scir-maps |
| $\deg(f)$ | bậc của một ánh xạ $f$ từ đường tròn tới chính nó | @sec:scir-maps |
| $m_n$ | ánh xạ của đường tròn quấn $n$ lần | @sec:scir-maps |
| $W_A$, $\mathrm{pt}$, $\ell_a$ | bó đường tròn trên $A$, điểm của nó và vòng của nó với $a : A$ | @sec:scir-bouquet |
| $\mathrm{Red}(A)$ | tập hợp các từ rút gọn theo các chữ cái $a^{+}$ và $a^{-}$ với $a : A$ | @sec:scir-bouquet |
| $\sigma_x$ | ánh xạ thêm chữ cái $x$ vào một từ rút gọn rồi rút gọn | @sec:scir-bouquet |
