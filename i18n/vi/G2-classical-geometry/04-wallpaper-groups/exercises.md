---
title: Bài tập
source: content/G2-classical-geometry/04-wallpaper-groups/exercises.md
source_hash: "fb52a2af"
translator: agent
reviewed_by: ""
---

::: exercise exr:wpg-frieze-letters {level=1}
Tìm nhóm diềm của mỗi đường viền.

1. $\ldots$ L L L L $\ldots$
2. $\ldots$ b d b d $\ldots$
3. $\ldots$ H H H H $\ldots$
4. $\ldots$ p b p b $\ldots$, với các chữ p và b ở cùng độ cao.
:::

::: exercise exr:wpg-lattice-type {level=1}
Tìm kiểu của lưới với mỗi cơ sở: (1) $(3, 0)$, $(0, 2)$; (2) $(2, 0)$, $(1, \sqrt{3})$; (3) $(1, 2)$, $(2, -1)$; (4) $(2, 1)$, $(3, 3)$.
:::

::: exercise exr:wpg-hex-orders {level=1}
Với những $n$ nào trong $\{2, 3, 4, 5, 6\}$ thì một phép quay cấp $n$ quanh $O$ biến $\Lambda_6$ thành chính nó?
:::

::: exercise exr:wpg-reduce-hand {level=2}
Rút gọn cơ sở $(6, 1)$, $(10, 3)$ bằng @alg:wpg-lattice-reduce. Tìm kiểu và diện tích của lưới.
:::

::: exercise exr:wpg-p4g-point-group {level=2}
Liệt kê tám ma trận của nhóm điểm của p4g. Với những ma trận nào thì có một phần tử của p4g với ma trận đó là một phép phản xạ?
:::

::: exercise exr:wpg-frieze-generators {level=2}
Chứng tỏ rằng mỗi nhóm diềm được sinh bởi nhiều nhất ba phần tử. Những nhóm diềm nào được sinh bởi một phần tử?
:::

::: exercise exr:wpg-symmorphic-four {level=2}
Chứng tỏ rằng các nhóm pg, pmg, pgg và p4g của @thm:wpg-seventeen không là symmorphic, còn mười ba nhóm kia thì có.
:::

::: exercise exr:wpg-brick-wall {level=2}
Một bức tường được xây bằng các viên gạch kích thước $2 \times 1$. Các viên gạch của hàng $k \le y \le k + 1$ có các góc $(2m + k, k)$ với $m$ nguyên. Tìm lưới, các gương và nhóm của bức tường.
:::

::: exercise exr:wpg-no-translations {level=3}
Cho $G$ là một nhóm rời rạc các phép đẳng cự mà phép tịnh tiến duy nhất của nó là phép đồng nhất. Chứng tỏ rằng $G$ hữu hạn, nên nó là một trong các nhóm của @thm:ipl-leonardo.
:::

::: exercise exr:wpg-crystallographic-cyclotomic {level=3}
Hãy cho một chứng minh thứ ba của @thm:wpg-crystallographic. Chứng tỏ rằng đa thức đặc trưng của $R_{2\pi/n}$ có hệ số nguyên khi $R_{2\pi/n}$ giữ một lưới, và dùng bậc của $e^{2\pi i/n}$ trên $\mathbb{Q}$.
:::

::: exercise exr:wpg-forced-lattice {level=3}
Cho $G$ là một nhóm rời rạc các phép đẳng cự với $\Lambda \ne \{0\}$, và giả sử $G_0$ chứa một phép quay cấp $n \ge 3$. Chứng tỏ rằng $G$ là một nhóm hình nền.
:::

::: exercise exr:wpg-pm-pg {level=3}
Chứng tỏ rằng pm và pg không đẳng cấu với nhau như các nhóm trừu tượng, dù chúng có cùng nhóm điểm và cùng lưới.
:::

::: exercise exr:wpg-domain-p4g {level=3}
Tìm một miền cơ bản của p4g là một tam giác, và kiểm tra diện tích của nó bằng @prop:wpg-domain-area.
:::

::: exercise exr:wpg-compute-name {level=3 compute=true}
Với gói `examples/G2/wallpaper`, hãy dựng nhóm có cơ sở lưới $(3, 1)$, $(5, 2)$ và các phần tử sinh $R_{\pi/2}$ và $(S_0, (1/2, 1/2))$, và nhóm có cơ sở $(1, 0)$, $(21/2, \sqrt{3}/2)$ và các phần tử sinh $R_{2\pi/3}$ và $S_0$. In ra một cơ sở rút gọn, kiểu của lưới và tên của mỗi nhóm. Sau đó giải thích vì sao `New` thất bại với cơ sở $(1, 0)$, $(0, 1)$ và các phần tử sinh $R_{\pi/2}$ và $(S_0, (0, 1/2))$.
:::

::: exercise exr:wpg-fedorov {level=4 source=fedorov1891}
Fedorov đã đưa ra danh sách đầy đủ đầu tiên của mười bảy nhóm phẳng [@fedorov1891]. Dựa vào bài trình bày trong [@schattschneider1978], hãy ghép các nhóm của ông với các hàng của @thm:wpg-seventeen.
:::

::: exercise exr:wpg-polya-motif {level=4 source=polya1924}
Pólya đã vẽ một hoa văn cho mỗi nhóm trong mười bảy nhóm [@polya1924]. Chứng tỏ rằng mỗi nhóm hình nền $G$ là nhóm đối xứng đầy đủ của một hoa văn nào đó. Lấy một điểm $P$ có nhóm con ổn định tầm thường, và đặt tại mỗi điểm $g(P)$ ảnh của một họa tiết nhỏ không có đối xứng.
:::

::: exercise exr:wpg-full-symbols {level=4 source=schattschneider1978}
Hãy đọc các quy tắc cho ký hiệu quốc tế đầy đủ trong [@schattschneider1978]. Viết ký hiệu đầy đủ của mỗi nhóm trong mười bảy nhóm, và giải thích mỗi chữ cái từ các gương và các trục trượt của các hoa văn trong @fig:wpg-seventeen-a và @fig:wpg-seventeen-b.
:::

::: exercise exr:wpg-cost-list {level=4 source=conway2008}
Tìm mọi từ có dạng như trong @def:wpg-orbifold-signature mà giá của nó trong @thm:wpg-cost bằng $2$, và chứng tỏ rằng có đúng mười bảy từ như vậy [@conway2008].
:::

## Cùng trao đổi

- Chứng minh của @thm:wpg-seventeen là một cuộc xét trường hợp dài, còn sơ đồ của @fig:wpg-flowchart thì ngắn. Bạn sẽ dùng cái nào để thuyết phục một người bạn rằng chỉ có mười bảy nhóm?
- Giới hạn tinh thể học loại trừ một phép quay cấp $5$. Thế nhưng một số cách lát mặt phẳng, chẳng hạn các cách lát của Penrose, có một đối xứng bậc năm quanh một điểm. Chúng không thỏa mãn giả thiết nào của chương này?
- Dự án: chụp ảnh mười hoa văn trên tường, sàn nhà và vải, và gọi tên nhóm của mỗi hoa văn bằng @fig:wpg-flowchart. Những nhóm nào thường gặp, và những nhóm nào bạn không tìm thấy?
