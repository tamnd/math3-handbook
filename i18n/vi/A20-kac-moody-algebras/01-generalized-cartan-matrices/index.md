---
title: "Ma trận Cartan suy rộng"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/index.md
source_hash: "e288cc58"
translator: agent
reviewed_by: ""
---

Một đại số Lie nửa đơn phức có một ma trận Cartan, là một ma trận vuông gồm các số nguyên với $2$ trên đường chéo. Chương này bắt đầu từ đầu kia. Nó lấy một ma trận vuông bất kỳ gồm các số nguyên với $2$ trên đường chéo, các phần tử $a_{ij} \le 0$ ngoài đường chéo, và $a_{ij} = 0$ khi và chỉ khi $a_{ji} = 0$. Mỗi ma trận như vậy có đúng một trong ba kiểu: hữu hạn, afin hoặc bất định. Chúng ta tìm mọi ma trận của hai kiểu đầu, cùng với sơ đồ, các nhãn và hai số Coxeter $h$ và $h^\vee$ của chúng. Các ma trận kiểu hữu hạn là các ma trận Cartan của A9. Phần còn lại của cuốn sách dựng một đại số Lie từ mỗi ma trận và nghiên cứu đại số đó.

::: figure fig:gcmx-opening {fig=a20-gcmx-opening width=0.95}
Các vectơ $v$ với $Pv \ge 0$, cho bốn ma trận $P_1$, $P_2$, $P_3$ và $P_4$ của @sec:gcmx-opening. Với $P_1$ chúng lấp đầy một hình nêm trong góc phần tư dương. Với $P_2$ và $P_3$ chúng lấp đầy đường thẳng của một vectơ dương $\delta$ với $P\delta = 0$. Với $P_4$ hình nêm nằm trong góc phần tư âm.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận biết một ma trận có phải là ma trận Cartan suy rộng hay không, vẽ sơ đồ của nó, và chuyển qua lại giữa quy ước $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$ của cuốn sách này và ma trận $C$ của A9;
- quyết định một ma trận có đối xứng hóa được hay không từ các tích dọc theo các chu trình của nó, và tính ma trận chéo $D$;
- chứng minh rằng một ma trận không phân tích được có đúng một trong ba kiểu;
- tìm kiểu của nó từ nghiệm Perron của $2I - A$, từ một vectơ dương, hoặc từ dạng $B$;
- phát biểu và chứng minh danh sách các ma trận kiểu hữu hạn và danh sách các ma trận kiểu afin;
- tính các nhãn, các đối nhãn, $h$ và $h^\vee$ của mỗi sơ đồ afin, và dựng sơ đồ kiểu $X^{(1)}$ từ nghiệm cao nhất của kiểu $X$;
- quyết định một ma trận có hyperbolic hay không, và chứng minh rằng $E_{10}$ là hyperbolic với định thức $-1$.

## Kiến thức cần có

Từ A9 bạn cần [[cartan-matrix|ma trận Cartan]] của một [[root-system|hệ nghiệm]] (@def:dynk-cartan-matrix), [[dynkin-diagram|sơ đồ Dynkin]] của nó, và phân loại các sơ đồ liên thông (@thm:dynk-diagrams). @sec:gcmx-marks dùng [[highest-root|nghiệm cao nhất]] (@def:dynk-highest-root) và [[root-system-coxeter-number|số Coxeter]] (@prop:wgrp-coxeter-table). Từ A2 bạn cần [[perron-root|nghiệm Perron]] của một [[irreducible-matrix|ma trận bất khả quy]] không âm (@thm:man-perron-frobenius), các dạng [[positive-definite|xác định dương]] và [[positive-semidefinite|nửa xác định dương]], [[signature|ký số]] của một dạng, và định luật quán tính Sylvester (@thm:form-sylvester).
