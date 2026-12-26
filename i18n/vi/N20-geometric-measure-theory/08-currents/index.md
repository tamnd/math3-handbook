---
title: "Dòng"
source: content/N20-geometric-measure-theory/08-currents/index.md
source_hash: "d6a097d0"
translator: agent
reviewed_by: ""
---

Lấy $k$ đường tròn bán kính $1/k$ và rải chúng trên một hình vuông. Tổng độ dài của chúng là $2\pi$ với mọi $k$. Tổng độ dài không hề giảm, và các đường tròn đến gần mọi điểm của hình vuông. Nhưng tích phân của một $1$-dạng trơn cố định trên tất cả các đường tròn đó tiến tới $0$. @fig:curr-opening cho thấy các bước đầu. Giới hạn của các đường cong theo nghĩa tập hợp giữ lại quá nhiều, còn giới hạn theo nghĩa phiếm hàm trên các dạng giữ lại những gì mà một biên cần.

::: figure fig:curr-opening {fig=n20-curr-opening width=0.95}
Bộ $k$ đường tròn bán kính $1/k$ trong một hình vuông cạnh $2$, với $k = 2, 4, 8$. Tổng độ dài là $2\pi$ trong mỗi hình vuông. Tổng diện tích của $k$ hình tròn là $\pi/k$.
:::

Trong chương này, một mặt là tác động của nó lên các dạng. Một phiếm hàm như vậy là một *dòng* (current). Nó có biên và có diện tích, và ta có thể cộng, đẩy tới, cắt và so sánh các đối tượng như vậy. Chương 9 dùng chúng để tìm các mặt có diện tích nhỏ nhất.

## Mục tiêu

Sau chương này bạn có thể:

- tính đối khối lượng (comass) của một dạng và khối lượng của một dòng;
- tính biên và ảnh của các dòng, và dùng công thức đồng luân;
- chứng minh rằng một dòng chuẩn tắc có số chiều cao nhất là một hàm có biến phân bị chặn;
- cho biết dòng nào là dòng khả trường hay dòng nguyên, và cắt chúng thành các lát cắt;
- ước lượng một chuẩn phẳng từ cả hai phía, bằng một phần lấp và bằng một dạng.

## Kiến thức cần có

Từ A2: lũy thừa ngoài và tích trong của chúng (@def:wedge-exterior-power, @prop:wedge-inner, @thm:wedge-gram-volume, @prop:wedge-induced). Từ G4: các dạng, phép kéo lùi và $d$ (@def:dfm-k-form, @def:dfm-pullback, @thm:dfm-pullback-d, @thm:dfm-dd-zero), định hướng biên (@def:stk-boundary-orientation), định lý Stokes (@thm:stk-stokes), và phân hoạch đơn vị (@thm:pou-partition-exists). Từ N6: định lý Tonelli (@thm:fub-tonelli), định lý hội tụ bị trội (@thm:mct-dominated), các hàm đơn điệu (@thm:ldiff-monotone) và các hàm làm trơn (@prop:lsp-mollify). Từ N7: tách các tập lồi (@thm:hahn-separation-strict), mở rộng phiếm hàm (@thm:hahn-norming) và phân bố (@def:lcvx-distribution).

Từ Chương 1: các độ đo vectơ (@prop:hcov-polar, @thm:hcov-vector-riesz). Từ Chương 2: mở rộng các ánh xạ Lipschitz (@thm:lipf-kirszbraun) và định lý Rademacher (@thm:lipf-rademacher). Từ Chương 4: mặt phẳng tiếp xúc, các mảnh, và công thức diện tích cùng công thức đối diện tích trên các tập khả trường (@cor:rcfb-locality, @lem:rcfb-pieces, @lem:rcfb-tangential, @thm:rcfb-area, @thm:rcfb-coarea). Từ Chương 6: các hàm có biến phân bị chặn, tính compact và công thức đối diện tích của chúng (@def:fper-bv, @thm:fper-compactness, @thm:fper-coarea).

“Mục 8.3” và các cách viết tương tự chỉ các mục của chương này. Tập $U$ luôn là một tập con mở của $\mathbb{R}^n$, và $e_1, \dots, e_n$ là cơ sở chính tắc. Độ đo $\mathcal{H}^m$ có hằng số như trong Chương 1.
