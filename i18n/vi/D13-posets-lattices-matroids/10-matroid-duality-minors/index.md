---
title: "Minor, tính đối ngẫu và tính biểu diễn được"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/index.md
source_hash: "87100103"
translator: agent
reviewed_by: ""
---

Một cây khung của một đồ thị phẳng đã vẽ bỏ ra ngoài một số cạnh, và các cạnh này tạo thành một cây khung của đồ thị đối ngẫu. Chương này chỉ ra rằng điều tương tự xảy ra trong mọi matroid: phần bù của các cơ sở là các cơ sở của một matroid thứ hai, đó là matroid đối ngẫu. Sau đó chương tạo ra các matroid nhỏ hơn bằng hai phép toán, phép xóa và phép co. Với các công cụ này, chương trả lời ba câu hỏi. Theo ngôn ngữ của matroid, những đồ thị nào là đồ thị phẳng? Những matroid nào đến từ các vectơ trên một trường cho trước? Và những matroid nào không thể tách thành hai matroid nhỏ hơn? @fig:mdm-trees cho thấy hình đầu tiên, và @sec:mdm-opening giải thích hình đó.

::: figure fig:mdm-trees {fig=d13-mdm-trees width=0.6}
Đồ thị phẳng đã vẽ $G$ với các cạnh $a = 12$, $b = 13$, $c = 23$, $d = 24$, $e = 34$ (chấm, nét liền) và đồ thị đối ngẫu $G^{*}$ của nó (vòng tròn, nét đứt). Vòng tròn ở trên cùng là đỉnh của mặt ngoài. Mỗi cạnh nét đứt cắt đúng một cạnh nét liền, đó là cạnh cùng tên. Các cạnh nét liền đậm $a, c, e$ tạo thành một cây khung của $G$. Các cạnh nét đứt đậm $b^{*}, d^{*}$ cắt hai cạnh còn lại, và chúng tạo thành một cây khung của $G^{*}$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính matroid đối ngẫu của một matroid, các đối mạch và các phần tử đối khuyên của nó, và tìm các lát cắt tối tiểu của một đồ thị và đồ thị đối ngẫu của một đồ thị phẳng đã vẽ;
- xóa và co các phần tử, tính hàm hạng của một minor, và liên hệ các phẳng của $M / e$ với một đoạn trong dàn các phẳng của $M$;
- chứng minh rằng một đồ thị là đồ thị phẳng khi và chỉ khi matroid đối ngẫu của matroid của nó là matroid của một đồ thị;
- đưa một ma trận về dạng $(I \mid D)$, viết một ma trận cho matroid đối ngẫu, và quyết định bằng cách đếm những matroid đều hạng 2 nào đến từ các vectơ trên $\mathbb{F}_p$;
- chứng minh định lý Tutte: một matroid là nhị phân khi và chỉ khi nó không có minor nào đẳng cấu với $U_{2,4}$;
- quyết định trên những trường nào thì matroid Fano và matroid không Fano đến từ các vectơ, và dùng bất đẳng thức Ingleton để chỉ ra rằng không có họ vectơ nào cho matroid Vámos;
- tìm các thành phần của một matroid và chứng minh rằng khi bỏ đi một phần tử, một matroid liên thông vẫn còn một minor liên thông.

## Kiến thức cần có

Bạn cần Chương 8: cơ sở, hàm hạng và các luật của nó (@prop:mtd-bases, @thm:mtd-rank), mạch và mạch cơ bản (@thm:mtd-circuits, @prop:mtd-fundamental, @prop:mtd-strong-elimination), bao đóng, phẳng và siêu phẳng (@def:mtd-closure, @def:mtd-flat, @prop:mtd-flats), và các ví dụ của @sec:mtd-small. Từ Chương 9, bạn cần dàn các phẳng (@def:glt-lattice-of-flats) và @prop:glt-intervals. Từ D1, bạn cần [[multigraph|đa đồ thị]], [[spanning-tree|cây khung]] (@prop:tree-forest-edges), [[plane-graph|đồ thị phẳng đã vẽ]], mặt, định lý đường cong Jordan cho đa giác và công thức Euler (@def:face, @thm:col-jordan, @thm:euler-formula). Từ D3, bạn cần [[plane-dual-graph|đồ thị đối ngẫu]] (@def:kur-dual), minor của đồ thị và định lý Wagner (@def:kur-minor, @thm:kur-wagner), và [[k-connected-graph|đồ thị 2-liên thông]] (@def:kcon-k-connected). Từ A1, bạn cần không gian null của một ma trận, các phép biến đổi hàng và số chiều của tổng các không gian con (@def:null-space, @prop:row-operation-product, @thm:dimension-of-sum, @thm:rank-nullity-maps). Với tư cách khái niệm, matroid đối ngẫu và minor của một matroid có nơi định nghĩa ở Chương 8 của C7. Chương này không dùng cuốn đó: nó định nghĩa lại cả hai khái niệm và chứng minh những gì nó dùng.
