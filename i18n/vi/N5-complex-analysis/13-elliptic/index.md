---
title: Hàm eliptic
source: content/N5-complex-analysis/13-elliptic/index.md
source_hash: "049366ec"
translator: agent
reviewed_by: ""
---

Các hàm $\sin z$ và $e^{z}$ lặp lại chính mình theo một hướng: $e^{z + 2\pi i} = e^z$. Một hàm nguyên khác hằng không thể lặp lại chính mình theo hai hướng độc lập, vì khi đó nó bị chặn trên một hình bình hành và do đó trên toàn $\mathbb{C}$. Một hàm phân hình thì có thể. @fig:ell-opening cho thấy lưới các điểm $m \omega_1 + n \omega_2$ mà một hàm như vậy lặp lại theo, và một ô của lưới chứa mọi giá trị của nó.

::: figure fig:ell-opening {fig=n5-ell-opening width=0.6}
Một dàn $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ với một hình bình hành cơ bản $P$ (tô bóng) và một số ảnh tịnh tiến của nó theo các điểm dàn. Một hàm eliptic nhận cùng một giá trị tại $z$ và tại mỗi điểm $z + \omega$, $\omega \in \Lambda$.
:::

Các hàm như vậy được gọi là hàm eliptic, vì lần đầu chúng xuất hiện như hàm ngược của các tích phân cho độ dài của một elip. Lý thuyết này nối ba lĩnh vực: giải tích phức, cho ra các hàm; đại số, cho ra phương trình bậc ba $y^2 = 4x^3 - g_2 x - g_3$ mà chúng thỏa mãn; và số học của các dàn, phân loại chúng. Cung của một con lắc, độ dài của một elip và luật nhóm trên một đường cong bậc ba đều xuất phát từ một hàm duy nhất, hàm Weierstrass $\wp$.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu và dùng các định lý Liouville về hàm eliptic: không có cực điểm nghĩa là hằng, tổng các thặng dư bằng $0$, và số không điểm bằng số cực điểm;
- định nghĩa $\wp$ bằng tổng trên dàn, tìm chuỗi Laurent của nó, và suy ra phương trình vi phân của nó;
- giải thích vì sao $z \mapsto (\wp(z), \wp'(z))$ ánh xạ xuyến lên một đường cong bậc ba, và cộng các điểm trên đường cong;
- tính các tích phân eliptic đầy đủ và chu kỳ của một con lắc bằng trung bình cộng-nhân;
- mô tả các dàn sai khác một phép co giãn bằng nhóm modula và bất biến $j$.

## Kiến thức cần có

Chương dùng định lý Liouville (@thm:cif-liouville), chuỗi Laurent và cực điểm (@thm:laur-laurent, @def:laur-pole, @def:laur-meromorphic), định lý thặng dư (@thm:res-residue-theorem) và nguyên lý acgumen (@thm:argp-argument-principle). Các ánh xạ Möbius của nửa mặt phẳng trên lấy từ Chương 9 (@def:conf-mobius).
