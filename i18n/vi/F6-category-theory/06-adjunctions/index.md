---
title: Phép liên hợp
source: content/F6-category-theory/06-adjunctions/index.md
source_hash: "9b93baca"
translator: agent
reviewed_by: ""
---

Mỗi tập trước đều có một vật tự do. Nhóm tự do trên một tập, nhóm abel tự do, môđun tự do với một cơ sở cho trước và vành đa thức đều đi kèm một tính chất phổ dụng. Một đồng cấu đi ra từ vật tự do cũng chính là một ánh xạ đi ra từ tập các phần tử sinh. @fig:adj-free vẽ điều này cho một ánh xạ từ một tập hai chữ cái đến nhóm đối xứng $S_3$.

::: figure fig:adj-free {fig=f6-adj-free width=0.85}
Một ánh xạ từ một tập hai phần tử đến $S_3$ và đồng cấu từ nhóm tự do mà nó xác định. Bên trái: tập $S = \{a, b\}$, phép nhúng các phần tử sinh $\eta_S \colon S \to U F(S)$, một ánh xạ $\varphi \colon S \to U(S_3)$, và đồng cấu $\bar\varphi \colon F(S) \to S_3$, với ánh xạ nền $U(\bar\varphi)$ vẽ nét đứt và $U(\bar\varphi) \circ \eta_S = \varphi$. Bên phải: các từ $e$, $a$, $b$, $ab$, $ba$ và $b^2$ của $F(S)$ và ảnh của chúng trong $S_3$, với $\varphi(a) = (1\,2)$ và $\varphi(b) = (1\,2\,3)$. Chương trình tính giá trị của mọi từ rút gọn có độ dài nhiều nhất $4$. Nó kiểm tra rằng $\bar\varphi(uv) = \bar\varphi(u) \bar\varphi(v)$ với mọi $u$ và $v$ như vậy mà $uv$ có độ dài nhiều nhất $4$, rằng $\bar\varphi$ trùng với $\varphi$ trên $a$ và $b$, và rằng $\bar\varphi$ là toàn ánh lên $S_3$.
:::

Chương này đọc tính chất phổ dụng như một song ánh giữa hai tập Hom, mỗi tập nằm trong một trong hai phạm trù:
$$ \mathsf{Grp}(F(S), G) \cong \mathsf{Set}(S, U(G)) . $$
Ở đây $F$ là hàm tử tự do và $U$ là hàm tử quên. Song ánh này tự nhiên theo $S$ và theo $G$, và một song ánh tự nhiên như vậy là một phép liên hợp. Hàm tử tự do là liên hợp trái của hàm tử quên.

Phép liên hợp có mặt ở khắp nơi. Abel hóa của một nhóm, tôpô rời rạc và tôpô thô, tích và đối tích, luật mũ cho các ánh xạ giữa các không gian, compact hóa Stone-Čech và bao đóng của một tập con đều là các liên hợp. Một phép liên hợp có một đơn vị và một đối đơn vị, là hai phép biến đổi tự nhiên thỏa hai đẳng thức tam giác, và chúng cho một định nghĩa thứ hai. Một liên hợp phải bảo toàn giới hạn, nên hàm tử quên của các nhóm bảo toàn giới hạn vì nó có một liên hợp trái. Giữa các tập sắp thứ tự bộ phận, một phép liên hợp là một liên thông Galois. Trên các vật mà tại đó đơn vị và đối đơn vị là đẳng cấu, mọi phép liên hợp đều là một tương đương.

Một gói Go `galois` tính các liên hợp của các ánh xạ đơn điệu giữa các tập sắp thứ tự bộ phận hữu hạn và các toán tử bao đóng của chúng. Nó cũng kiểm tra các đẳng thức tam giác của một phép liên hợp giữa các phạm trù hữu hạn cho bởi bảng.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các tính chất phổ dụng của nhóm tự do, môđun tự do, vành đa thức và abel hóa dưới dạng các song ánh tự nhiên giữa các tập Hom;
- định nghĩa một phép liên hợp bằng các tập Hom, bằng một đơn vị và một đối đơn vị với các đẳng thức tam giác, và bằng các mũi tên phổ dụng, và chuyển qua lại giữa ba định nghĩa;
- nhận ra các phép liên hợp chuẩn giữa tập, nhóm, vành, không gian và tập sắp thứ tự bộ phận, và quyết định trong các trường hợp đơn giản xem một hàm tử có liên hợp trái hay liên hợp phải hay không;
- mô tả một phạm trù con phản xạ, và tính phản xạ vào các nhóm abel, vào các không gian Hausdorff và vào các không gian Hausdorff compact;
- chứng minh rằng liên hợp là duy nhất, rằng các phép liên hợp hợp thành được, và rằng liên hợp phải bảo toàn giới hạn, và dùng điều này để chỉ ra rằng một hàm tử không có liên hợp;
- tính các liên thông Galois giữa các tập sắp thứ tự bộ phận hữu hạn, các toán tử bao đóng và các phần tử đóng của chúng, bằng một chương trình;
- biến một tương đương phạm trù thành một tương đương liên hợp, và thu hẹp một phép liên hợp thành một tương đương.

## Kiến thức cần có

Từ Chương 2, bạn cần [[functor|hàm tử]], [[forgetful-functor|hàm tử quên]], [[natural-transformation|phép biến đổi tự nhiên]] và [[natural-isomorphism|đẳng cấu tự nhiên]]. Từ Chương 3, bạn cần [[equivalence-of-categories|tương đương phạm trù]] và [[fully-faithful-functor|hàm tử đầy đủ và trung thành]]. Từ Chương 4, bạn cần [[representable-functor|hàm tử biểu diễn được]], [[universal-element|phần tử phổ dụng]] và [[yoneda-lemma|bổ đề Yoneda]]. Từ Chương 5, bạn cần [[categorical-limit|giới hạn]], [[categorical-colimit|đối giới hạn]] và [[preserves-limits|bảo toàn giới hạn]]. Từ A3, bạn cần [[free-group|nhóm tự do]] (A3, Chương 11) và [[abelianization|abel hóa]] (A3, Chương 3). Từ A4, bạn cần [[polynomial-ring|vành đa thức]] (A4, Chương 5) và [[free-module|môđun tự do]] (A4, Chương 8). Từ G1, bạn cần [[discrete-topology|tôpô rời rạc]] và [[indiscrete-topology|tôpô thô]], [[kuratowski-closure-operator|toán tử bao đóng Kuratowski]] (G1, Chương 1), [[stone-cech-compactification|compact hóa Stone-Čech]] (G1, Chương 9) và [[compact-open-topology|tôpô compact-mở]] (G1, Chương 12).
