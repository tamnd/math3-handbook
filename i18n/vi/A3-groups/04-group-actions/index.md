---
title: Tác động nhóm, quỹ đạo và phương trình lớp
source: content/A3-groups/04-group-actions/index.md
source_hash: "e9e3911f"
translator: agent
reviewed_by: ""
---

Hãy cầm một hình lập phương và đếm các phép quay của nó. Chọn mặt trên. Một phép quay có thể mang mặt đó tới bất kỳ mặt nào trong sáu mặt, và một khi mặt trên đã có chỗ, có bốn phép quay một phần tư vòng quanh trục đi qua mặt đó. Vậy hình lập phương có $6 \cdot 4 = 24$ phép quay (@fig:act-opening). Phép đếm không dùng danh sách các phép quay nào: nó dùng cách nhóm di chuyển các mặt.

::: figure fig:act-opening {fig=a3-act-opening width=0.95}
Bên trái: bốn phép quay quanh trục thẳng đứng giữ cố định mặt trên. Bên phải: các phép quay mang mặt trên tới từng mặt trong sáu mặt. Tích của hai số là cấp của nhóm, $6 \cdot 4 = 24$.
:::

Một nhóm di chuyển các điểm của một tập được gọi là tác động lên tập đó. Các mặt của một hình lập phương, các đỉnh của một hình vuông, các vectơ của $\mathbb{R}^n$, các cách tô màu một vòng cổ và chính nhóm đó với phép liên hợp đều là các tập có một nhóm tác động lên. Mỗi tác động cắt tập thành các quỹ đạo, và định lý quỹ đạo-nhóm con ổn định nói rằng kích thước của một quỹ đạo nhân với kích thước của một nhóm con ổn định bằng cấp của nhóm.

Chương này định nghĩa tác động, quỹ đạo và nhóm con ổn định, rồi chứng minh định lý quỹ đạo-nhóm con ổn định. Nó chứng minh định lý Cayley, rằng mọi nhóm đều là một nhóm hoán vị, và một phép kiểm tra nhóm con chuẩn tắc bằng chỉ số. Tác động của một nhóm lên chính nó bằng phép liên hợp cho phương trình lớp, và từ đó cho tâm của một $p$-nhóm. Bổ đề Burnside đếm các quỹ đạo, chẳng hạn các vòng cổ của F1, và định lý Cauchy cho các phần tử có cấp nguyên tố. Hai chương trình ngắn tìm các quỹ đạo và đếm chúng.

## Mục tiêu

Sau chương này, bạn có thể:

- nhận ra một tác động, và viết nó thành một đồng cấu tới một nhóm đối xứng;
- tìm các quỹ đạo, nhóm con ổn định và điểm bất động, bằng tay và bằng một chương trình;
- đếm các phần tử của một nhóm các phép đối xứng bằng định lý quỹ đạo-nhóm con ổn định;
- tìm các lớp liên hợp, tâm hóa tử và chuẩn hóa tử của các nhóm nhỏ, và viết phương trình lớp của chúng;
- chứng minh rằng một $p$-nhóm có tâm không tầm thường và một nhóm cấp $p^2$ là abel;
- đếm các cách tô màu và các vòng cổ sai khác một phép đối xứng bằng bổ đề Burnside;
- chứng minh định lý Cauchy, và dùng nó để tìm các phần tử có cấp nguyên tố.

## Kiến thức cần có

Từ tập sách đi kèm về chứng minh, bạn cần [[equivalence-relation|quan hệ tương đương]] và [[partition|phân hoạch]] (Chương 6), [[binomial-coefficient|hệ số nhị thức]] (Chương 7), và [[fermat-little-theorem|định lý Fermat nhỏ]] cùng với chứng minh của nó bằng vòng cổ (Chương 9). Từ A1, bạn cần các ma trận tác động lên vectơ. Từ Chương 1 tới Chương 3, bạn cần [[symmetric-group|nhóm đối xứng]], [[dihedral-group|nhóm nhị diện]], [[subgroup|nhóm con]], [[subgroup-coset|lớp kề]] và [[group-index|chỉ số]], định lý Lagrange, [[group-homomorphism|đồng cấu]] cùng với [[group-kernel|hạt nhân]] của chúng, [[normal-subgroup|nhóm con chuẩn tắc]], [[conjugate-element|phép liên hợp]] và [[center-of-group|tâm]].
