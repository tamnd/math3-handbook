---
title: Tóm tắt
source: content/F14-monoidal-categories/02-coherence/summary.md
source_hash: "42dadbab"
translator: agent
reviewed_by: ""
---

- Một từ là một biểu thức có dấu ngoặc theo các chữ và $I$. Các chữ của nó, theo đúng thứ tự, lập thành dãy chữ của nó (@def:mlch-word). Phạm trù monoidal tự do $\mathcal{F}(S)$ có các từ làm vật và các hợp thành hình thức của $\alpha$, $\lambda$ và $\rho$ làm cấu xạ (@def:mlch-free). Mỗi cách chọn các vật $X_s$ trong một phạm trù monoidal cho đúng một hàm tử monoidal ngặt đi từ $\mathcal{F}(S)$ (@prop:mlch-free).
- Một tự hàm tử môđun là một hàm tử $F$ cùng với các đẳng cấu $\gamma \colon F(X) \otimes Y \to F(X \otimes Y)$ và hai quy tắc (@def:mlch-module-endofunctor). Một cấu xạ giữa hai tự hàm tử môđun được xác định bởi giá trị của nó tại $I$ (@lem:mlch-value). Chúng lập thành một phạm trù monoidal ngặt $\mathcal{E}(\mathcal{C})$ với phép hợp thành (@prop:mlch-endofunctors-strict).
- Trong một phạm trù monoidal ngặt, $\alpha$, $\lambda$ và $\rho$ là các ánh xạ đồng nhất (@def:mlch-strict). Hàm tử $A \mapsto A \otimes -$ là một tương đương monoidal từ $\mathcal{C}$ tới $\mathcal{E}(\mathcal{C})$, nên mỗi phạm trù monoidal tương đương với một phạm trù ngặt (@thm:mlch-strictification).
- Có đúng một cấu xạ hình thức giữa hai từ có cùng dãy chữ, và không có cấu xạ nào giữa hai từ có dãy chữ khác nhau (@thm:mlch-coherence). Vậy mỗi biểu đồ hình thức giao hoán trong mỗi phạm trù monoidal (@cor:mlch-diagrams).
- Định lý không nói gì về các biểu đồ trong đó hai từ tình cờ có cùng giá trị, hoặc có các ánh xạ khác (@ex:mlch-not-formal). Dù chọn các tích thế nào, một khung của các tập hợp đếm được cũng không ngặt (@prop:mlch-isbell). Một số phạm trù monoidal không tương đương với một phạm trù vừa ngặt vừa là phạm trù khung (@prop:mlch-skeletal).
- Với một hàm tử monoidal lỏng, mọi cách đi từ các nhân tử $F(X_1), \dots, F(X_n)$ tới $F$ của tích của chúng đều cho cùng một ánh xạ (@thm:mlch-iterated). Mỗi hàm tử monoidal mạnh trở thành một hàm tử ngặt sau khi ta ngặt hóa cả hai phạm trù (@prop:mlch-strict-functor).
- Với $n$ nhân tử, một đường đi từ cách đặt mọi dấu ngoặc ở bên trái tới cách đặt mọi dấu ngoặc ở bên phải có từ $n - 2$ đến $(n - 1)(n - 2)/2$ bước (@prop:mlch-routes). Các cách đặt dấu ngoặc là các đỉnh của đa diện kết hợp.
- Định lý nhất quán có hai chứng minh khác. Một chứng minh khép các mặt của đồ thị các cách đặt dấu ngoặc bằng ngũ giác và bằng các hình vuông. Chứng minh kia đưa mỗi từ về dạng chuẩn của nó, và Mathlib dùng nó cho chiến thuật `monoidal`.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\bar v$ | dãy chữ của một từ $v$, tức dãy các chữ của nó | @sec:mlch-formal |
| $r(p)$ | dạng chuẩn của một dãy $p$, với mọi dấu ngoặc ở bên phải | @sec:mlch-formal |
| $\mathcal{F}(S)$ | phạm trù monoidal tự do trên tập hợp $S$ | @sec:mlch-formal |
| $\operatorname{ev}_X$ | hàm tử ngặt đi từ $\mathcal{F}(S)$ và gửi mỗi chữ $s$ tới $X_s$ | @sec:mlch-formal |
| $v(X)$ | vật $\operatorname{ev}_X(v)$, một tích của các vật $X_s$ | @sec:mlch-formal |
| $(F, \gamma)$ | một tự hàm tử môđun với các ánh xạ cấu trúc của nó | @sec:mlch-cayley |
| $\mathcal{E}(\mathcal{C})$ | phạm trù monoidal ngặt của các tự hàm tử môđun của $\mathcal{C}$ | @sec:mlch-cayley |
| $\Lambda$ | tương đương $A \mapsto A \otimes -$ từ $\mathcal{C}$ tới $\mathcal{E}(\mathcal{C})$ | @sec:mlch-strictification |
| $\varphi_v$ | ánh xạ tiêu chuẩn của một hàm tử monoidal cho từ $v$ | @sec:mlch-functors |
| $[\mathbf{X}]$ | tích của một dãy các vật $\mathbf{X}$, với mọi dấu ngoặc ở bên phải | @sec:mlch-functors |
| $m(w)$ | độ đo của một từ $w$, mà mỗi bước làm giảm | @sec:mlch-rewriting |
