---
title: "Đa thức hyperbolic và quy hoạch hyperbolic"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/index.md
source_hash: "40455b36"
translator: agent
reviewed_by: ""
---

Định thức của ma trận đối xứng $X - t I$ chỉ có các nghiệm thực theo $t$. Nhiều đa thức khác cũng có tính chất này theo một hướng: các tích của các dạng tuyến tính, dạng Lorentz $t^2 - \lVert x \rVert^2$, và các đa thức đối xứng sơ cấp. Một đa thức như vậy được gọi là hyperbolic, và các nghiệm của nó có những tính chất giống như các trị riêng. Các điểm có mọi nghiệm $\ge 0$ lập thành một nón lồi đóng. Với $x_1 x_2 x_3$ và các đạo hàm của nó, các nón là $\mathbb{R}^3_+$, một nón tròn và một nửa không gian (@fig:hpbl-elementary). Gårding tìm ra điều này năm 1959, và năm 1997 Güler chứng minh rằng các nón này có những hàm chắn tốt cho các phương pháp điểm trong.

::: figure fig:hpbl-elementary {fig=c17-hpbl-elementary width=0.9}
Mặt phẳng $x_1 + x_2 + x_3 = 1$ cắt nón của $e_3$ theo tam giác có các đỉnh $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$, và cắt nón của $e_2$ theo hình tròn $x_1^2 + x_2^2 + x_3^2 \le 1$. Hình tròn có tâm $(\frac13, \frac13, \frac13)$ và bán kính $\sqrt{2/3}$, và đường tròn biên của nó đi qua các đỉnh. Nửa không gian của $e_1$ chứa toàn bộ mặt phẳng.
:::

Chương này chứng minh định lý Gårding cùng các hệ quả của nó: các hàm lõm sinh ra từ các nghiệm, các hàm lồi của các trị riêng, các nón đạo hàm lồng nhau, các mặt lộ và hàm chắn $-\log p$. Chương kết thúc với câu hỏi: có phải mọi nón như vậy đều là một lát cắt của nón các ma trận nửa xác định dương hay không. Trong ba biến, câu trả lời là có, theo định lý Helton và Vinnikov; định lý này chỉ được phát biểu, không chứng minh. Trong trường hợp tổng quát, khẳng định đó là giả thuyết Lax tổng quát.

Các chương trình nằm trong `examples/C17/hyperbolic/`.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra một đa thức có hyperbolic theo một hướng hay không, và tính các trị riêng của một điểm;
- chứng minh định lý Gårding: nón hyperbolic là lồi, và nó như nhau với mọi hướng nằm trong nó;
- chứng minh rằng $p^{1/m}$ lõm trên nón, và rằng các hàm lồi đối xứng của các trị riêng là lồi;
- dùng các nón đạo hàm của $p$ và bội của một điểm, và chứng minh rằng mọi mặt của nón đều là mặt lộ;
- chứng minh rằng $-\log p$ là một hàm chắn tự tương hợp với tham số $m$, và viết một quy hoạch hyperbolic;
- viết $e_{n-1}$ thành định thức của một chùm ma trận đối xứng, và phát biểu định lý Helton-Vinnikov, định lý Brändén và giả thuyết Lax tổng quát.

## Kiến thức cần có

Từ Chương 8: các phổ diện và các quy hoạch nón (@def:cprg-spectrahedron, @def:cprg-conic-program). Từ C4: phép tách (@thm:cvxs-separation), phép thử bằng ma trận Hesse (@prop:cvxf-hessian-test), các hàm lõm loga (@def:cvxf-log-concave), các hàm tự tương hợp (@def:ipm-self-concordant) và các hàm chắn của quy hoạch tuyến tính và quy hoạch nón (@def:ipm-log-barrier, @prop:ipm-socp-barrier, @def:ipm-sdp). Từ N1 đến N3: định lý Rolle (@thm:rolle), bất đẳng thức giữa các trung bình (@prop:lag-am-gm), đẳng thức Euler (@prop:euler-homogeneous), định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass-rn) và các thành phần liên thông (@def:mcon-component, @thm:mcon-components). Từ A1 và A2: định lý phổ (@thm:spectral-real) và căn bậc hai của các ma trận nửa xác định dương (@thm:spec-square-root).
