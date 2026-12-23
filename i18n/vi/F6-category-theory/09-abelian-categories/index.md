---
title: Phạm trù cộng tính và phạm trù abel
source: content/F6-category-theory/09-abelian-categories/index.md
source_hash: "796b1902"
translator: agent
reviewed_by: ""
---

Trong phạm trù $\mathsf{Ab}$ các nhóm abel, các cấu xạ giữa hai vật lập thành một nhóm abel. Hai đồng cấu $f, g \colon A \to B$ có tổng $f + g$, và phép hợp thành phân phối với tổng này. Mỗi đồng cấu có một hạt nhân và một đối hạt nhân, và định lý đẳng cấu thứ nhất đồng nhất $A / \ker f$ với ảnh của $f$. Các phạm trù môđun $\mathsf{Mod}_R$ có cùng cấu trúc đó. Một phạm trù abel là một phạm trù có cấu trúc này, được viết chỉ bằng ngôn ngữ cấu xạ. Trong một phạm trù abel, dãy khớp có nghĩa, và @fig:abc-exact cho thấy hai dãy khớp ngắn của các nhóm abel hữu hạn.

::: figure fig:abc-exact {fig=f6-abc-exact width=0.9}
Các dãy khớp ngắn của các nhóm abel hữu hạn, trong đó cấp của nhóm ở giữa bằng tích các cấp của hai nhóm ở ngoài. Bên trái: dãy $0 \to \mathbb{Z}/4 \to \mathbb{Z}/12 \to \mathbb{Z}/3 \to 0$, trong đó ánh xạ thứ nhất là $x \mapsto 3x$ và ánh xạ thứ hai là phép rút gọn modulo $3$. Các cấp là $4$, $12$ và $3$, và $12 = 4 \cdot 3$. Bên phải: các dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ và $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ có cùng các cấp $2$, $4$ và $2$, nhưng $\mathbb{Z}/4$ có một phần tử cấp $4$ còn $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ thì không. Chương trình kiểm tra tính khớp tại mỗi vị trí bằng cách liệt kê các hạt nhân và các ảnh, và tìm cấp của các phần tử.
:::

Chương này xây dựng định nghĩa theo từng bước. Một vật không cho các cấu xạ không. Các nhóm abel cấu xạ cho các phạm trù tiền cộng tính, và các song tích cho các phạm trù cộng tính, trong đó một cấu xạ giữa các tổng trực tiếp là một ma trận các cấu xạ. Hạt nhân và đối hạt nhân là các giới hạn và đối giới hạn có dạng đặc biệt. Một phạm trù abel là một phạm trù cộng tính có hạt nhân và đối hạt nhân, trong đó đối ảnh và ảnh của mỗi cấu xạ trùng nhau. Sau đó các hàm tử giữa các phạm trù abel có thể bảo toàn tính khớp ở bên trái, ở bên phải hoặc ở cả hai bên, và các hàm tử Hom cùng các hàm tử liên hợp là những ví dụ đầu tiên.

Phần cuối của chương chứng minh bổ đề năm và bổ đề con rắn bằng các phép săn biểu đồ trong môđun. Định lý nhúng Freyd-Mitchell nói rằng mọi phạm trù abel nhỏ đều nhúng được vào một phạm trù môđun bằng một hàm tử khớp, đầy đủ và trung thành. Vậy các phép săn này chứng minh các bổ đề trong mọi phạm trù abel.

Một gói Go `abelian` tính toán với các đồng cấu giữa các nhóm abel hữu hạn $\mathbb{Z}/n_1 \oplus \dots \oplus \mathbb{Z}/n_k$, cho bởi các ma trận nguyên. Nó tìm các hạt nhân và các ảnh, và kiểm tra tính khớp. Nó tính hạt nhân và đối hạt nhân của một ma trận nguyên bằng dạng chuẩn Smith. Nó cũng tính ánh xạ nối của bổ đề con rắn và kiểm tra bổ đề năm trên các ví dụ hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa vật không và cấu xạ không, và tìm chúng trong các tập có điểm gốc, các nhóm và các môđun;
- định nghĩa phạm trù tiền cộng tính, phạm trù cộng tính và song tích, và tính toán với các cấu xạ giữa các song tích như với các ma trận;
- định nghĩa hạt nhân và đối hạt nhân bằng tính chất phổ dụng, tính chúng cho các ma trận nguyên bằng dạng chuẩn Smith, và kiểm tra đơn cấu bằng hạt nhân;
- định nghĩa phạm trù abel, chứng minh rằng một phạm trù cộng tính có hạt nhân và đối hạt nhân là abel đúng khi đối ảnh và ảnh trùng nhau, và chỉ ra rằng một số phạm trù cộng tính không là abel;
- định nghĩa hàm tử khớp trái, hàm tử khớp phải và hàm tử khớp, và chứng minh rằng các hàm tử Hom là khớp trái và các hàm tử liên hợp bảo toàn tính khớp ở một bên;
- chứng minh bổ đề năm, bổ đề con rắn và bổ đề chín bằng các phép săn biểu đồ;
- phát biểu định lý nhúng Freyd-Mitchell, và giải thích vì sao các phép săn trong môđun chứng minh các bổ đề trong mọi phạm trù abel.

## Kiến thức cần có

Chương này dùng [[category|các phạm trù]], [[functor|các hàm tử]], [[monomorphism|các đơn cấu]] và [[epimorphism|các toàn cấu]] (@def:cat-mono-epi), [[categorical-product|các tích]] và [[coproduct|các đối tích]] (@def:lim-product), [[equalizer|các bộ cân bằng]] và [[coequalizer|các bộ đối cân bằng]] (@def:lim-equalizer), và [[adjunction|các phép liên hợp]] (@def:adj-adjunction). Các ví dụ đến từ [[abelian-group|các nhóm abel]] và [[module|các môđun]] (A3 và A4). Chương này cũng dùng [[exact-sequence|các dãy khớp]] của các không gian vectơ (@def:quo-exact-sequence), [[split-exact-sequence|các dãy khớp chẻ ra]] của các môđun (@def:modh-split) và [[smith-normal-form|dạng chuẩn Smith]] (@thm:snf-smith).
