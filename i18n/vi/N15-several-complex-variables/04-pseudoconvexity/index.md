---
title: "Hàm đa điều hòa dưới và tính giả lồi"
source: content/N15-several-complex-variables/04-pseudoconvexity/index.md
source_hash: "a9b91f8a"
translator: agent
reviewed_by: ""
---

Mặt cầu đơn vị trong $\mathbb{C}^2$ có hai phía. Ở phía trong, trên hình cầu, hàm $\frac{1}{1 - z}$ chỉnh hình, và hàm này không thể đi xa hơn tại điểm $(1, 0)$. Ở phía ngoài, không hàm nào có một điểm như vậy. Theo @cor:hart-isolated, mỗi hàm chỉnh hình với $\lvert (z, w) \rvert > 1$ thác triển được lên toàn bộ $\mathbb{C}^2$. Hai phía trơn như nhau. Làm sao một hàm có thể thấy được mình đang ở phía nào?

Ta hãy nhìn đường thẳng phức $z = 1$, đường thẳng này chạm mặt cầu tại $(1, 0)$, và hàm $\rho = \lvert z \rvert^2 + \lvert w \rvert^2 - 1$. Trên một đường tròn quanh điểm đó trong đường thẳng này, ta có
$$ \rho(1, r e^{i\theta}) = r^2 > 0 = \rho(1, 0) . $$ {#eq:plsh-two-sides}
Vậy ở gần điểm này, đường thẳng ở phía ngoài, như trong @fig:plsh-two-sides. Đường thẳng không cắt một miền ở phía trong. Trong một miền ở phía ngoài, ta có thể đẩy các đĩa nhỏ qua mặt cầu, trong khi các đường tròn biên của chúng vẫn ở lại trong miền. Theo nguyên lý cực đại, mọi hàm chỉnh hình phải đi theo các đĩa.

::: figure fig:plsh-two-sides {fig=n15-plsh-two-sides width=0.95 panels=2}
Mặt cầu đơn vị của $\mathbb{C}^2$ trong mặt phẳng của $\operatorname{Re} z$ và $\operatorname{Re} w$, ở gần điểm $(1, 0)$, và đường thẳng phức $z = 1$. Phía được tô là miền đang xét. Bên trái: đường thẳng chạm miền từ bên ngoài. Bên phải: đường thẳng ở trong miền, trừ một điểm, và ở gần đường thẳng có những đĩa ở trong miền.
:::

Bước đầu tiên là một lớp hàm: các hàm đa điều hòa dưới. Giá trị của một hàm như vậy tại tâm của một đĩa không vượt quá trung bình của hàm trên đường tròn biên. Lớp này chứa mọi hàm $\log \lvert f \rvert$ với $f$ chỉnh hình. Nhưng các hàm đa điều hòa dưới dễ dựng hơn nhiều, vì ta được phép lấy giá trị lớn nhất của nhiều hàm và dán các hàm. Một miền là giả lồi nếu có một hàm như vậy dần tới $\infty$ ở biên.

Bốn điều kiện hóa ra là như nhau: một điều kiện về khoảng cách đến biên, một điều kiện về các hàm, một điều kiện về các tập compact và một điều kiện về các đĩa di động. Với một biên trơn còn có điều kiện thứ năm, là điều kiện Levi. Đó là dấu của một ma trận các đạo hàm cấp hai trên một không gian phức có số chiều $n - 1$, và ta tính được dấu này. Mỗi miền chỉnh hình đều giả lồi. Chiều ngược lại là bài toán Levi, và Chương 6 giải bài toán đó.

Trên đường đi còn có một kết quả nữa. Bổ đề Hartogs về các hàm điều hòa dưới lấp một chỗ còn thiếu của Chương 1: một hàm chỉnh hình theo từng biến là hàm chỉnh hình.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định bằng bất đẳng thức giá trị trung bình, hoặc bằng các đạo hàm cấp hai, xem một hàm có điều hòa dưới hoặc đa điều hòa dưới hay không;
- dùng bổ đề Hartogs, và giải thích vì sao một hàm chỉnh hình theo từng biến là hàm chỉnh hình;
- tính dạng Levi của một hàm và của một biên, và theo dõi cả hai dạng qua các ánh xạ chỉnh hình;
- chứng minh rằng một tập là giả lồi bằng các hàm, các phép toán, các đĩa hoặc một phép kiểm tra địa phương, và dùng một họ các đĩa để chỉ ra rằng một tập không giả lồi;
- thay một hàm vét cạn đa điều hòa dưới liên tục bằng một hàm trơn có dạng Levi xác định dương;
- tìm các điểm giả lồi yếu và các điểm giả lồi mạnh của một biên trơn;
- quyết định xem những miền ống nào và những miền Hartogs nào là giả lồi.

## Kiến thức cần có

Từ Chương 1 ta dùng:

- các đạo hàm $\partial_j$ và $\bar\partial_j$ cùng với quy tắc dây chuyền @eq:hsev-chain;
- @prop:hsev-osgood, @thm:hsev-taylor, @prop:hsev-estimates, @thm:hsev-equivalent và chuỗi @eq:hsev-geometric;
- @thm:hsev-inverse, @def:hsev-biholomorphic và, trong các bài tập, @thm:hsev-identity.

Từ Chương 2 ta dùng @thm:hart-extension và @cor:hart-isolated trong phần mở đầu, và @lem:hart-tori trong một bài tập. Từ Chương 3 ta dùng:

- @def:dhol-domain, @def:dhol-hull và @thm:dhol-cartan-thullen;
- phần 1 của @prop:dhol-operations, và các ví dụ @eq:dhol-figure và @eq:dhol-triangle;
- trong một bài tập, @thm:dhol-reinhardt.

N5 trình bày các hàm điều hòa trong mặt phẳng: @thm:harm-mean-value và @thm:harm-dirichlet-disc. Từ N6 ta dùng @thm:mct-monotone, @thm:mct-fatou, @thm:mct-parameter-derivative, @eq:cvar-polar-plane, các định lý Tonelli và Fubini, và các hàm làm trơn, @def:lsp-mollifier. N3 cho ta @cor:baire-category và các đa thức lượng giác, @cor:sw-trigonometric. Từ N2 ta dùng @thm:inverse-function, @rem:inv-ck, @thm:taylor-second-order-rn và @prop:ext-convex-hessian, còn từ N1 ta dùng ba dây cung của một hàm lồi, @lem:mvt-three-chords.

Như trước, $\Delta$ là đĩa đơn vị và $D(a, r)$ là một đĩa mở. Hình cầu mở có tâm $p$ và bán kính $r$ là $B(p, r)$, và $B_n$ là hình cầu đơn vị trong $\mathbb{C}^n$. Ta viết $\langle w, z \rangle = \sum w_j \bar z_j$, và $\lambda$ là độ đo Lebesgue. Trong $\mathbb{C}^2$ các biến là $(z, w)$, và một vectơ là $(s, t)$. Các chương trình nằm ở `examples/N15/levi/`.
