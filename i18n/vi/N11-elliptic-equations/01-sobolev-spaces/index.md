---
title: "Không gian Sobolev"
source: content/N11-elliptic-equations/01-sobolev-spaces/index.md
source_hash: "65b2c5f0"
translator: agent
reviewed_by: ""
---

Một thanh được làm từ hai kim loại, nối với nhau tại $x = 0$. Nửa bên trái dẫn nhiệt tốt gấp đôi nửa bên phải. Ở trạng thái cân bằng, thông lượng nhiệt qua mọi điểm là như nhau, nên độ dốc của nhiệt độ ở bên phải gấp đôi độ dốc ở bên trái. Đồ thị của nhiệt độ có một góc tại chỗ nối. Vậy hàm mà tự nhiên chọn không thuộc lớp $C^1$, và ta cần một không gian hàm trong đó nó có đạo hàm.

@fig:esb-opening cho thấy cùng góc đó như một giới hạn. Các hàm trơn uốn cong ngày càng gấp, còn năng lượng của chúng vẫn bị chặn.

::: figure fig:esb-opening {fig=n11-esb-opening width=0.95}
(a) Các hàm $u_k(x) = \sqrt{x^2 + k^{-2}}$ trên $(-1, 1)$ với $k = 2, 4, 8$, và giới hạn $|x|$ của chúng. (b) Các đạo hàm của chúng. (c) Các năng lượng $\int_{-1}^1 u_k'^2 \, dx$ với $k = 1, \dots, 16$. Chúng tăng tới $2$, là tích phân của bình phương độ dốc $\pm 1$ của $|x|$.
:::

Chương này xây dựng các không gian Sobolev. Một hàm thuộc một không gian như vậy nếu nó và các đạo hàm của nó thuộc $L^p$, trong đó các đạo hàm được định nghĩa bằng tích phân từng phần. Các không gian này đầy đủ, nên giới hạn của các hàm có năng lượng bị chặn tồn tại. Cái giá phải trả là một hàm chỉ được xác định sai khác một tập không, và giá trị của nó trên biên của một miền cần một định nghĩa riêng.

## Mục tiêu

Sau chương này bạn có thể:

- xác định xem một hàm có đạo hàm yếu hay không, và tính đạo hàm đó;
- xác định những lũy thừa nào của $|x|$ thuộc $W^{1,p}$;
- xấp xỉ một hàm Sobolev bằng các hàm trơn, bên trong một tập và tới tận biên;
- thác triển các hàm Sobolev từ một miền Lipschitz ra toàn không gian, và nói vì sao một điểm lùi không cho phép điều đó;
- gán giá trị biên cho một hàm Sobolev, và dùng chúng trong tích phân từng phần;
- xác định những hàm nào trên đường tròn là giá trị biên của các hàm có năng lượng hữu hạn.

## Kiến thức cần có

Từ N6: các không gian $L^p$, phép làm trơn (@prop:lsp-mollify) và tính liên tục của phép tịnh tiến (@prop:lsp-translation). Từ N7: các hàm thử và đạo hàm của phân bố (@def:lcvx-derivative), và các không gian phản xạ. Từ N8: định lý Plancherel và các không gian $H^s(\mathbb{R}^n)$ (@def:tdis-sobolev), cho các Mục 1.3, 1.7 và 1.9. Từ N9: không gian năng lượng (@def:psv-energy), định lý Rademacher (@prop:phj-rademacher) và nguyên lý Dirichlet.

$U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, $n \ge 1$. Ta viết $V \Subset U$ nếu $\bar V$ compact và nằm trong $U$. Chuẩn của $L^p(U)$ là $\lVert \cdot \rVert_{L^p(U)}$, và $p'$ là số mũ liên hợp, $\frac1p + \frac1{p'} = 1$. $B_r(x)$ là hình cầu mở tâm $x$ bán kính $r$, và $B_r = B_r(0)$. *Hàm thử* là các phần tử của $C_c^\infty(U)$, và $\rho_\varepsilon$ là hàm làm trơn của N7, bằng $0$ ngoài $B_\varepsilon$. Một hàm *thuộc lớp $C^k$ trên $\bar U$* nếu nó thuộc lớp $C^k$ trên một tập mở chứa $\bar U$. Một *hàm cắt* cho một tập compact $K \subset U$ là một hàm $\chi \in C_c^\infty(U)$ với $0 \le \chi \le 1$ và $\chi = 1$ gần $K$. Các hàm đều là hàm thực, trừ những chỗ dùng biến đổi Fourier.
