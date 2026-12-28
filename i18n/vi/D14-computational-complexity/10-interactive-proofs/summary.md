---
title: "Tóm tắt"
source: content/D14-computational-complexity/10-interactive-proofs/summary.md
source_hash: "9b6512c2"
translator: agent
reviewed_by: ""
---

- Lớp $\mathrm{IP}$ gồm các tập có một bộ kiểm chứng chạy trong thời gian đa thức với đồng xu bí mật: với các từ thuộc tập, có một bên chứng minh được chấp nhận với xác suất ít nhất là $\frac23$, và với các từ không thuộc tập, mỗi bên chứng minh được chấp nhận với xác suất nhiều nhất là $\frac13$. Khi không có đồng xu, lớp này là $\mathrm{NP}$ (@prop:ipsp-deterministic). Có thể làm cho sai số nhiều nhất là $2^{-q(n)}$ với mỗi đa thức $q$ (@prop:ipsp-repeat).
- Bên chứng minh tốt nhất được tìm bằng các tổng theo các câu hỏi và các giá trị lớn nhất theo các câu trả lời. Vậy $\mathrm{IP} \subseteq \mathrm{PSPACE}$ (@prop:ipsp-in-pspace).
- Tập $\mathrm{GNI}$ có một giao thức với nhiều nhất hai vòng và tính đầy đủ với xác suất $1$ (@thm:ipsp-gni), và tập này thuộc $\mathrm{AM}$ (@cor:ipsp-gni-am).
- Ta có $\mathrm{MA} \subseteq \mathrm{AM} \subseteq \Pi_2^p$ (@thm:ipsp-am-pi-two). Với đồng xu công khai và một số lượng thông điệp không đổi, ta chỉ được các tập trong $\mathrm{AM}$ (@thm:ipsp-babai-moran).
- Nếu việc thuộc $S$ có các chứng chỉ, thì một giao thức AM phân biệt được $|S| \geq K$ với $|S| \leq \frac K2$ (@thm:ipsp-set-lower-bound). Nếu $\mathrm{GI}$ là $\mathrm{NP}$-đầy đủ, thì $\mathrm{PH} = \Sigma_2^p$ (@thm:ipsp-gi-not-complete).
- Tổng trên $\{0, 1\}^n$ của một đa thức có bậc nhiều nhất là $d$ theo mỗi biến trong $n$ biến của đa thức có một giao thức với $n$ vòng, tính đầy đủ với xác suất $1$ và sai số nhiều nhất là $\frac{nd}{p}$ trong $\mathbb{F}_p$ (@thm:ipsp-sum-check). Vậy số phép gán thỏa mãn có một chứng minh tương tác (@thm:ipsp-sharp-sat), và $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{IP}$ (@cor:ipsp-ph).
- Ta có $\mathrm{IP} = \mathrm{PSPACE}$, với đồng xu công khai và tính đầy đủ với xác suất $1$ (@thm:ipsp-shamir). Với mỗi mở rộng $\tilde{A}$ của $A$, ta có $\mathrm{PSPACE}^A \subseteq \mathrm{IP}^{\tilde{A}}$ (@prop:ipsp-algebrizes).
- Nếu $\mathrm{PSPACE} \subseteq \mathrm{P/poly}$, thì $\mathrm{PSPACE} = \mathrm{MA}$ (@thm:ipsp-pspace-ma). Có một lời sấm $A$ với $\mathrm{coNP}^A \not\subseteq \mathrm{IP}^A$ (@thm:ipsp-fortnow-sipser).
- Được phát biểu mà không chứng minh: $\mathrm{MIP} = \mathrm{NEXP}$ (@thm:ipsp-mip), và các tập có các mạch cỡ đa thức với độ sâu nhỏ mà một máy viết ra được trong không gian lôgarit thì có các chứng minh tương tác với một bên chứng minh chạy trong thời gian đa thức (@thm:ipsp-delegation).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{IP}$ | các tập có chứng minh tương tác | @sec:ipsp-protocols |
| $N(h)$ | số từ gồm các kết quả tung mà bên chứng minh tốt nhất thắng sau lịch sử $h$ | @sec:ipsp-protocols |
| $\mathrm{GI}$ | các cặp đồ thị đẳng cấu | @sec:ipsp-non-isomorphism |
| $\mathrm{GNI}$ | các cặp đồ thị không đẳng cấu | @sec:ipsp-non-isomorphism |
| $\mathrm{MA}$ | các tập có một giao thức trong đó Merlin viết và Arthur kiểm tra bằng đồng xu | @sec:ipsp-public-coins |
| $\mathrm{AM}$ | các tập có một giao thức trong đó Arthur gửi các đồng xu và Merlin trả lời | @sec:ipsp-public-coins |
| $\hat\varphi$ | đa thức của công thức $\varphi$ | @sec:ipsp-sum-check |
| $\forall_i, \exists_i$ | các toán tử của các lượng từ trên các đa thức | @sec:ipsp-shamir |
| $\Lambda_i$ | phép tuyến tính hóa theo $x_i$ | @sec:ipsp-shamir |
| $\tilde{A}$ | một mở rộng của tập $A$ | @sec:ipsp-shamir |
| $\mathrm{MIP}$ | các tập có chứng minh tương tác nhiều bên chứng minh | @sec:ipsp-many-provers |
