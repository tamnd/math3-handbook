---
title: Toán tử liên hợp và phổ của một toán tử bị chặn
source: content/N7-functional-analysis/08-spectrum/index.md
source_hash: "5729d704"
translator: agent
reviewed_by: ""
---

Một ma trận vuông $A$ khả nghịch khi và chỉ khi $A x = 0$ chỉ xảy ra với $x = 0$. Vậy $z - A$ khả nghịch với mọi số phức $z$, trừ hữu hạn trị riêng của $A$. Với một toán tử $T$ trên một không gian vô hạn chiều, $z - T$ có thể là đơn ánh mà vẫn không có nghịch đảo bị chặn. Tập các số $z$ mà $z - T$ không có nghịch đảo bị chặn là phổ của $T$. @fig:sptr-opening vẽ tập này cho bốn toán tử của Chương 3.

::: figure fig:sptr-opening {fig=n7-sptr-opening width=0.95}
Phổ của bốn toán tử của Chương 3 trong mặt phẳng phức, với đường tròn đơn vị để làm mốc. Phép dịch phải $S$ trên $\ell^2$: đĩa đơn vị đóng. Toán tử nhân $M$ trên $L^2[0, 1]$: đoạn $[0, 1]$. Toán tử Volterra $V$: điểm $0$. Toán tử $K$ của sợi dây: các điểm $1/(n^2 \pi^2)$ với $n = 1, 2, \ldots$, và giới hạn $0$ của chúng.
:::

Ba toán tử $S$, $M$ và $V$ không có trị riêng nào, nhưng mỗi toán tử đều có phổ khác rỗng. Phổ của một toán tử bị chặn trên một không gian Banach phức $X \ne \{0\}$ là một tập compact khác rỗng, và môđun lớn nhất của các điểm của nó là giới hạn của $\lVert T^n \rVert^{1/n}$. Trên một không gian Hilbert, toán tử liên hợp $T^*$ cho thêm cấu trúc. Một toán tử tự liên hợp có phổ thực, nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của $\langle x, T x \rangle$ trên mặt cầu đơn vị.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng toán tử liên hợp của một toán tử bị chặn trên một không gian Hilbert và trên một không gian Banach, và tính nó cho các toán tử của Chương 3;
- tìm phổ của một toán tử, và tách nó thành phổ điểm, phổ liên tục và phổ dư;
- chứng minh rằng phổ compact và khác rỗng, nhờ đẳng thức giải thức và các giá trị trung bình của giải thức trên các đường tròn;
- tính bán kính phổ bằng công thức Gelfand, và tìm phổ của một đa thức của $T$;
- định vị phổ của một toán tử tự liên hợp hoặc chuẩn tắc nhờ miền giá trị số;
- mô tả phép dịch như phép nhân với $z$ trên không gian Hardy, và phân tích một hàm chỉnh hình bị chặn nhờ tích Blaschke của nó.

## Kiến thức cần có

Từ A2 bạn cần ma trận liên hợp (@thm:cip-adjoint-exists), các ma trận tự liên hợp và chuẩn tắc (@thm:cip-self-adjoint-real, @def:spec-normal) và công thức Gelfand cho ma trận (@thm:man-gelfand). Từ N2 bạn cần định lý Green (@thm:green-general), và từ N3 bạn cần chuỗi Neumann (@prop:cmap-neumann, @cor:cmap-invertible-open). Từ N5 bạn cần định lý Liouville (@thm:cif-liouville) và các tích Blaschke (@thm:ent-blaschke-condition). Từ các chương trước bạn cần định lý Riesz-Fréchet (@thm:hilb-riesz-frechet), bốn toán tử của Chương 3 (@sec:bop-examples), các phiếm hàm đạt chuẩn của Chương 4 (@thm:hahn-norming) và định lý toán tử ngược bị chặn (@thm:omap-bounded-inverse).

Từ chương này trở đi, các vô hướng là số phức. Các không gian $L^2[0, 1]$ và $\ell^p$ giờ chứa các hàm và các dãy phức, và $V$, $S$, $M$ và $K$ tác động lên chúng theo cùng các công thức. Các kết quả của các Chương 3 đến 5 vẫn đúng với vô hướng phức, với cùng các chứng minh. Với định lý Hahn-Banach, dạng phức là @thm:hahn-complex, và dạng phức của @thm:hahn-norming là @exr:hahn-complex-real. Tích trong $\langle x, y \rangle$ tuyến tính theo $y$ và tuyến tính liên hợp theo $x$, như trong A2. Một không gian Banach $X$ là phức và $X \ne \{0\}$, và $I$ là ánh xạ đồng nhất trên $X$. Ta viết $z - T$ thay cho $z I - T$.
