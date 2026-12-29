---
title: "Đường, phép vận chuyển và các luật grupoit"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/index.md
source_hash: "d63f0a31"
translator: agent
reviewed_by: ""
---

Mỗi đường trong một kiểu có một nghịch đảo, hai đường có chung một đầu mút có một hợp thành, và mọi hàm đều chuyển đường thành đường. Không luật nào trong các luật này là tiên đề. Mỗi luật được suy ra từ quy nạp đường, và mỗi luật đúng sai khác một đường ở cao hơn một tầng. Chương này xây dựng phần đại số đó, và mọi chương sau đều dùng nó.

::: figure fig:pths-square {fig=f11-pths-square width=0.85}
Bên trái: trong một mặt phẳng có một lỗ, một vòng đi hai lượt quanh lỗ, và đường đứng yên tại điểm gốc của vòng đó. Không phép biến dạng nào trong mặt phẳng có lỗ đưa đường này thành đường kia. Bên phải: một hình vuông gồm các đường, đi từ $a$ tới $d$. Hai lối đi dọc theo các cạnh là hai đường, và phép lấp $\alpha$ là một đường giữa chúng.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- hợp thành và lấy nghịch đảo các đường, chứng minh các luật grupoit và luật ngũ giác bằng quy nạp đường, và nói luật nào đúng theo định nghĩa, luật nào đúng nhờ một đường;
- dùng $\mathrm{ap}$, $\mathrm{apd}$, các đồng luân và tính tự nhiên, và tính phép vận chuyển trong các họ thường gặp;
- mô tả các đường trong một kiểu gồm các cặp bằng một ánh xạ khả nghịch hai phía;
- định nghĩa không gian vòng của các kiểu có điểm gốc, hai phép ghép râu và hai hợp thành ngang, và chứng minh rằng không gian vòng bậc hai có tính giao hoán;
- tính kiểu đồng nhất của các kiểu tổng và của các số tự nhiên bằng phương pháp mã hóa và giải mã;
- tính các thành phần và các nhóm vòng của grupoit tác động của một nhóm hữu hạn, xem như một mô hình bằng tập hợp.

## Kiến thức cần có

Bạn cần [[identity-type]] cùng [[path-induction]] và quy nạp đường có gốc (@sec:mltt-identity, @thm:mltt-based-induction), và các phép toán trên đường của F7 (@prop:idty-symm, @prop:idty-trans, @thm:idty-groupoid, @prop:idty-ap, @def:idty-transport, @prop:idty-transport). Bạn cần các [[sigma-type|kiểu Σ]] và hàm khử của chúng (@sec:mltt-pi-sigma), các kiểu $\mathbf{0}$, $\mathbf{1}$, $A + B$ và $\mathbb{N}$ (@sec:mltt-data), và các họ được định nghĩa bằng đệ quy vào một vũ trụ (@sec:mltt-universes). Một tương đương là một [[bi-invertible-map]] (@def:idty-equivalence). @sec:pths-groupoid-models dùng tác động nhóm, quỹ đạo và nhóm con ổn định (@thm:act-orbit-stabilizer).
