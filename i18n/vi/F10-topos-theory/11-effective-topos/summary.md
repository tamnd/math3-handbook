---
title: "Tóm tắt"
source: content/F10-topos-theory/11-effective-topos/summary.md
source_hash: "a42c6cc2"
translator: agent
reviewed_by: ""
---

- Một đại số tổ hợp tử bộ phận là một tập có một phép áp dụng bộ phận và các phần tử $\mathsf{k}, \mathsf{s}$ (@def:eftp-pca). Nhờ phép trừu tượng hóa, mỗi biểu thức theo các biến cho một phần tử (@prop:eftp-combinatory-completeness). Vậy các cặp, các trường hợp, các hạng thức số, các điểm bất động và phép đệ quy đều tồn tại (@prop:eftp-programs).
- Đại số thứ nhất của Kleene $\mathcal{K}_1$ áp dụng các mã của các chương trình vào các số (@ex:eftp-kleene-first). Mô hình đồ thị $\mathcal{P}(\mathbb{N})$ là toàn phần, và mỗi hàm trên các số là một phần tử của nó (@thm:eftp-graph-model).
- Một assembly là một tập với các tập phần tử hiện thực hóa khác rỗng, và các ánh xạ của nó là các hàm có một phần tử theo dõi (@def:eftp-assembly). Các assembly có các giới hạn hữu hạn (@prop:eftp-assemblies) nhưng không phải thương nào cũng tồn tại (@ex:eftp-no-quotient), nên chúng không tạo thành một topos. Các tập khiêm tốn chính là các quan hệ tương đương bộ phận (@def:eftp-modest).
- Với thứ tự đều, các vị từ $X \to \mathcal{P}(\mathbb{A})$ tạo thành một tripos (@prop:eftp-tripos), và logic của nó đúng đắn đối với phép suy diễn trực giác (@lem:eftp-deduction).
- Các tập có một vị từ bằng nhau cùng các quan hệ hàm tạo thành $\mathsf{RT}(\mathbb{A})$ (@def:eftp-topos). Nó là một topos với $\Omega \cong (\mathcal{P}(\mathbb{A}), \Leftrightarrow)$ (@thm:eftp-effective-topos), và logic của nó là logic của tripos (@lem:eftp-logic). Topos hữu hiệu là $\mathsf{Eff} = \mathsf{RT}(\mathcal{K}_1)$.
- Các assembly là các vật tách đối với $\neg\neg$ (@prop:eftp-assemblies-embed). Các bó đối với $\neg\neg$ là các vật $\nabla Y$, nên chúng tạo thành một bản sao của $\mathsf{Set}$ (@thm:eftp-double-negation). Topos này không phải là một topos Grothendieck (@prop:eftp-not-grothendieck).
- Assembly $N$ là một vật số tự nhiên (@prop:eftp-numbers). Các ánh xạ $N \to N$ là các hàm có phần tử theo dõi: đó là các hàm tính được toàn phần trong $\mathsf{Eff}$, và là mọi hàm trên mô hình đồ thị (@thm:eftp-functions). Số học trong $\mathsf{RT}(\mathbb{A})$ là tính hiện thực hóa được của Kleene (@prop:eftp-arithmetic), và luật bài trung không đúng (@prop:eftp-no-decider).
- Gói `examples/F10/realizers` rút gọn các hạng thức của $\mathsf{k}$ và $\mathsf{s}$, chạy các chương trình của chương, và tính toán trong mô hình đồ thị.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{A}$ | một đại số tổ hợp tử bộ phận | @sec:eftp-pca |
| $e \simeq e'$ | đẳng thức Kleene: một vế có giá trị khi và chỉ khi vế kia có giá trị, và khi đó chúng bằng nhau | @sec:eftp-pca |
| $\mathsf{k}, \mathsf{s}, \mathsf{i}$ | các tổ hợp tử cơ bản, với $\mathsf{i} = \mathsf{s} \, \mathsf{k} \, \mathsf{k}$ | @sec:eftp-pca |
| $\mathsf{tt}, \mathsf{ff}$ | các giá trị chân lý $\mathsf{k}$ và $\mathsf{k} \, \mathsf{i}$ của một đại số | @sec:eftp-pca |
| $\lambda^*$ | phép trừu tượng hóa, như trong $\lambda^* x . \, e$ | @sec:eftp-pca |
| $\mathsf{p}$ | phép ghép cặp trong một đại số tổ hợp tử bộ phận | @sec:eftp-pca |
| $\mathsf{p}_0$ | phép chiếu thứ nhất của một cặp trong một đại số tổ hợp tử bộ phận | @sec:eftp-pca |
| $\mathsf{p}_1$ | phép chiếu thứ hai của một cặp trong một đại số tổ hợp tử bộ phận | @sec:eftp-pca |
| $\overline{n}$ | hạng thức số của $n$ | @sec:eftp-pca |
| $\operatorname{succ}$ | hàm kế tiếp trên các hạng thức số | @sec:eftp-pca |
| $\mathsf{z}, \mathsf{r}$ | phần tử điểm bất động và phần tử đệ quy | @sec:eftp-pca |
| $\mathcal{K}_1$ | đại số thứ nhất của Kleene | @sec:eftp-algebras |
| $\operatorname{cp}(m, n)$ | mã Cantor của một cặp số | @sec:eftp-algebras |
| $\Gamma_f$ | phần tử của mô hình đồ thị tính hàm $f$ | @sec:eftp-algebras |
| $\mathsf{Asm}(\mathbb{A})$ | phạm trù các assembly | @sec:eftp-assemblies |
| $\nabla Y$ | assembly trên $Y$ trong đó mỗi phần tử của $\mathbb{A}$ hiện thực hóa mỗi điểm | @sec:eftp-assemblies |
| $\phi \vdash \psi$ | cùng một phần tử hiện thực hóa $\phi(x) \Rightarrow \psi(x)$ với mọi $x$ | @sec:eftp-tripos |
| $\mathsf{RT}(\mathbb{A})$ | topos hiện thực hóa | @sec:eftp-objects |
| $\mathsf{Eff}$ | topos hữu hiệu $\mathsf{RT}(\mathcal{K}_1)$ | @sec:eftp-objects |
