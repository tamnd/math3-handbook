---
title: "Phép nhúng Sobolev và định lý Rellich-Kondrachov"
source: content/N11-elliptic-equations/02-sobolev-embeddings/index.md
source_hash: "3834e1dc"
translator: agent
reviewed_by: ""
---

Hãy dùng một cây kim mảnh đẩy mặt trống lên. Cần bao nhiêu năng lượng để nâng một điểm lên $1$? Lấy hình nón $u(x) = (1 - |x|/\varepsilon)_+$ có chiều cao $1$ trên hình cầu $B_\varepsilon$ trong $\mathbb{R}^n$. Độ dốc của nó là $1/\varepsilon$, nên năng lượng của nó là $\int |\nabla u|^2 \, dx = \omega_n \varepsilon^{n-2}$. Trên đường thẳng, số này là $2/\varepsilon$, và một đỉnh hẹp rất tốn năng lượng. Trong không gian, số này là $\frac{4\pi}{3} \varepsilon$, và một đỉnh hẹp gần như không tốn gì. Vậy một cận cho năng lượng không chặn được chiều cao của một hàm trên $\mathbb{R}^3$. Nó có chặn được đại lượng nào khác ngoài năng lượng không?

Có. Một đỉnh hẹp có thể tích nhỏ, và các lũy thừa cao của $u$ đặt chiều cao và thể tích lên hai đĩa cân. @fig:esm-opening cho thấy với đúng một lũy thừa thì hai hiệu ứng cân bằng nhau.

::: figure fig:esm-opening {fig=n11-esm-opening width=0.95}
(a) Bướu $u(x) = (1 - |x|^2)_+^2$ trong $\mathbb{R}^3$, vẽ dọc theo một đường thẳng qua $0$, và các bướu hẹp hơn $u(2x)$ và $u(4x)$. (b) Với mỗi bướu trong ba bướu, từ trái sang phải: chuẩn của gradient trong $L^2$, và các chuẩn của hàm trong $L^4$, $L^6$ và $L^{10}$. Mỗi chuẩn được chia cho giá trị của nó ở bướu thứ nhất. Chỉ chuẩn trong $L^6$ giảm cùng tốc độ với chuẩn của gradient.
:::

Một *phép nhúng* là một bất đẳng thức giữa các chuẩn: mỗi $u \in W^{1,p}$ thuộc một không gian thứ hai, và chuẩn thứ hai của $u$ không vượt quá một hằng số nhân với chuẩn thứ nhất. Chương này tìm mọi phép nhúng của các không gian $W^{k,p}$ vào các không gian $L^q$ và vào các không gian hàm liên tục Hölder. Sau đó ta đòi hỏi nhiều hơn. Từ một dãy bị chặn trong $W^{1,p}(U)$, ta muốn có một dãy con hội tụ trong $L^q(U)$. Tính compact này là công cụ tạo ra các nghiệm, các trị riêng và các hằng số trong phần còn lại của cuốn sách.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các số mũ của một phép nhúng bằng cách thay đổi tỉ lệ, và chỉ ra bằng một ví dụ rằng không có số mũ nào tốt hơn;
- chứng minh bất đẳng thức Sobolev khi $p < n$ và bất đẳng thức Morrey khi $p > n$;
- nói một hàm trong $W^{k,p}(U)$ thuộc những không gian nào, và vì sao miền có vai trò quan trọng;
- trích một dãy con hội tụ từ một dãy bị chặn trong $W^{1,p}(U)$, và nêu được những trường hợp không trích được dãy con như vậy;
- chặn một hàm bằng gradient của nó, nếu trung bình của nó bằng $0$ hoặc nếu nó bằng $0$ trên một tập lớn;
- tính hằng số tốt nhất cho các hàm xuyên tâm, và hằng số của một miền có hành lang hẹp.

## Kiến thức cần có

Từ Chương 1: phép xấp xỉ (@prop:esb-local-approximation), phép thác triển (@thm:esb-extension) và miền Lipschitz (@def:esb-lipschitz-domain). Từ N6: bất đẳng thức Hölder (@thm:lsp-holder), tọa độ cực (@thm:cvar-polar) và định lý Kolmogorov-Riesz (@thm:lsp-kolmogorov-riesz). Từ N3: định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli) và các hàm [[holder-continuous|liên tục Hölder]].

Các ký hiệu của Chương 1 được giữ nguyên. Đặc biệt, $B_r(x)$ là một hình cầu mở, $p'$ là số mũ liên hợp của $p$, và các hàm thử là các phần tử của $C_c^\infty(U)$. Thể tích của hình cầu đơn vị trong $\mathbb{R}^n$ là $\omega_n$, nên mặt cầu của nó có diện tích $n \omega_n$. Với một tập đo được $E$ có $0 < |E| < \infty$ và $u \in L^1(E)$, trung bình là
$$ u_E = \frac{1}{|E|} \int_E u \, dx , \qquad\text{và}\qquad u_{x,r} = u_{B_r(x)} . $$
$D^2 u$ là ma trận các đạo hàm yếu cấp hai, và $|D^2 u|$ là căn bậc hai của tổng các bình phương của chúng. $C$ là một hằng số có thể thay đổi từ dòng này sang dòng khác. Ta sẽ nói nó phụ thuộc vào những gì.
