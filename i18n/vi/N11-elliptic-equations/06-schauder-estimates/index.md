---
title: "Các ước lượng Schauder"
source: content/N11-elliptic-equations/06-schauder-estimates/index.md
source_hash: "3e073ecf"
translator: agent
reviewed_by: ""
---

Chương 4 chặn các đạo hàm cấp hai của một nghiệm theo nghĩa trung bình. Một kỹ sư lo ngại một vết nứt thì muốn biết chúng tại từng điểm. Nếu $f$ liên tục, thì các đạo hàm cấp hai của nghiệm của $-\Delta u = f$ có liên tục không?

Câu trả lời là không, nhưng chỉ sai một chút. Hàm $xy \sqrt{-\log r}$ có Laplacian liên tục, nhưng đạo hàm hỗn hợp của nó không bị chặn. Khoảng thiếu hụt là một lôgarit, và chỉ cần nhiều hơn tính liên tục một chút là bù được nó. Nếu $|f(x) - f(y)| \le C |x - y|^\gamma$ với một số $\gamma \in (0, 1)$, thì các đạo hàm cấp hai cũng thỏa mãn điều kiện đó. Đây là định lý Schauder, và chương này chứng minh định lý đó cho các toán tử có hệ số biến thiên.

::: figure fig:esc-opening {fig=n11-esc-opening width=0.95}
Hàm $u = xy \sqrt{-\log r}$ trên đường chéo $x = y$. (a) Giá trị của $-\Delta u$ theo $r$ trên thang lôgarit: nó tiến tới $0$ khi $r \to 0$. (b) Đạo hàm hỗn hợp $\partial_{12} u$ tại cùng các điểm đó: nó tăng không bị chặn. Đường nét đứt là $\sqrt{-\log r}$.
:::

Chứng minh có hai ý tưởng. Ý tưởng thứ nhất đo độ trơn của một hàm bằng trung bình của bình phương khoảng cách từ hàm đó tới một hằng số trong các hình cầu nhỏ. Các tích phân loại này rất hợp với nghiệm yếu. Ý tưởng thứ hai thay các hệ số trong một hình cầu nhỏ bằng các giá trị của chúng tại tâm. Với hệ số hằng thì các nghiệm trơn, và sai số của phép thay là nhỏ, vì các hệ số thay đổi ít trong một hình cầu nhỏ.

Một ước lượng cho những hàm mà ta chưa có thì trông vô ích. Thật ra nó tạo ra các hàm đó. Nếu mọi nghiệm của một họ bài toán thỏa mãn cùng một cận, thì ta có thể đi từ toán tử Laplace tới bất kỳ toán tử nào của họ, và nghiệm đi theo cùng ta. Vì vậy chương này kết thúc đúng như mong muốn: với một nghiệm của bài toán Dirichlet có các đạo hàm tới cấp hai liên tục tới tận biên.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định bằng các tích phân trên những hình cầu nhỏ xem một hàm có liên tục Hölder hay không;
- so sánh một nghiệm với nghiệm của phương trình có hệ số được đóng băng, và cộng các sai số trên mọi thang;
- phát biểu ước lượng Schauder bên trong và toàn cục, và nói hằng số phụ thuộc vào những gì;
- biến một ước lượng thành một định lý tồn tại bằng phương pháp liên tục;
- nâng độ trơn của một nghiệm từng bước một, cho các phương trình tuyến tính và cho $-\Delta u = f(u)$;
- đo một số mũ Hölder trên máy tính.

## Kiến thức cần có

Từ Chương 2: các không gian Hölder (@def:esm-holder-space) và định lý nhúng (@thm:esm-embedding). Từ Chương 3: nghiệm yếu (@def:ewk-weak-solution) và sự tồn tại của chúng (@thm:ewk-existence). Từ Chương 4: bất đẳng thức Caccioppoli (@prop:edq-caccioppoli), tính chính quy bên trong (@thm:edq-interior, @thm:edq-interior-smooth), tỉ sai phân (@lem:edq-rules) và bài toán Dirichlet trơn (@cor:edq-classical). Từ Chương 5: cận của một nghiệm theo dữ liệu của nó (@prop:emx-bound) và nghiệm cổ điển (@prop:emx-classical). Từ N3: định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli) và chuỗi Neumann (@prop:cmap-neumann). Từ N6: các điểm Lebesgue (@thm:ldiff-lebesgue-differentiation). Từ N7: định lý luân phiên Fredholm (@thm:fred-alternative). Từ N9: bất đẳng thức Poincaré (@prop:psv-poincare) và, trong các bài tập, bổ đề Weyl (@thm:plp-weyl).

Trong chương này $0 < \gamma < 1$, nếu không nói gì khác. Toán tử có dạng không divergence,
$$ Lu = -\sum_{i,j=1}^n a_{ij} \, \partial_{ij} u + b \cdot \nabla u + c u , $$ {#eq:esc-operator}
với $a_{ij} = a_{ji}$ và $A(x) \xi \cdot \xi \ge a_0 |\xi|^2$, $a_0 > 0$. Ta nói rằng $L$ *có các cận $a_0$, $\Lambda$ trên $U$* nếu điều này đúng và các chuẩn của mọi $a_{ij}$, $b_i$ và $c$ trong $C^{0,\gamma}(\bar U)$ không vượt quá $\Lambda$. Chữ $C$ chỉ các hằng số có thể thay đổi từ dòng này sang dòng khác; phần lời nói rõ chúng phụ thuộc vào những gì.
