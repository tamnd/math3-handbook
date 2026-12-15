---
title: Số tròn trăm gần nhất
source: content/S2-adding-and-subtracting/07-check-and-estimate/03-nearest-hundred.md
source_hash: "226cf1c8"
translator: agent
reviewed_by: ""
---

Một trường học có 368 học sinh. Cô hiệu trưởng nói rằng trường có “khoảng 400 học sinh”. Cô làm tròn đến số tròn trăm gần nhất. Hãy nhìn @fig:est-round-hundred. 368 nằm giữa 300 và 400. Từ 368 đến 400 là 32 bước. Từ 368 lùi về 300 là 68 bước. Vậy 400 là số tròn trăm gần hơn.

::: figure fig:est-round-hundred {fig=s2-est-round-hundred width=0.8}
Các số từ 300 đến 400. 324 gần 300 hơn, và 368 gần 400 hơn. Đường nét đứt đánh dấu 350, ở giữa.
:::

324 cách 300 là 24 bước và cách 400 là 76 bước, nên nó được làm tròn thành 300. Số ở giữa là 350, và nó được làm tròn lên thành 400, theo cùng quy tắc như với số tròn chục.

::: proposition prop:est-round-hundred (Làm tròn đến số tròn trăm gần nhất)
Để làm tròn một số đến số tròn trăm gần nhất, hãy nhìn chữ số hàng chục của nó. Nếu đó là 0, 1, 2, 3 hoặc 4, hãy làm tròn xuống: giữ nguyên số trăm, và đổi chữ số hàng chục và hàng đơn vị thành 0. Nếu đó là 5, 6, 7, 8 hoặc 9, hãy làm tròn lên: thêm một trăm, và đổi chữ số hàng chục và hàng đơn vị thành 0.
:::

::: proof (Vì sao lại như vậy)
Chữ số hàng chục cho bạn biết số đó có ở dưới điểm giữa hay không. Nếu chữ số hàng chục là 4 hoặc nhỏ hơn, số đó nhỏ hơn số tròn trăm ở dưới cộng 50, nên nó gần số tròn trăm ở dưới hơn. Nếu chữ số hàng chục là 5 hoặc lớn hơn, số đó ít nhất bằng số tròn trăm ở dưới cộng 50. Khi đó nó gần số tròn trăm ở trên hơn, hoặc nằm ở giữa, và quy tắc nói là làm tròn lên.
:::

::: example ex:est-round-hundreds (Làm tròn một vài số)
Làm tròn đến số tròn trăm gần nhất. 512 có 1 chục, nên được làm tròn xuống thành 500. 279 có 7 chục, nên được làm tròn lên thành 300. 951 có 5 chục, nên được làm tròn lên thành 1000. 48 có 4 chục và không có trăm nào, nên được làm tròn xuống thành 0.
:::

::: pitfall pit:est-round-twice (Làm tròn một lần, từ chính số đó)
Kim làm tròn 349 đến số tròn trăm gần nhất. Đầu tiên, bạn ấy làm tròn nó đến số tròn chục gần nhất: 350. Sau đó bạn ấy làm tròn 350 đến số tròn trăm gần nhất: 400. Nhưng 349 cách 300 là 49 bước và cách 400 là 51 bước. Nó gần 300 hơn. Làm tròn hai lần đã đẩy nó đi quá xa. Để làm tròn đến số tròn trăm gần nhất, hãy nhìn chữ số hàng chục của chính số đó: 349 có 4 chục, nên nó được làm tròn thành 300.
:::

::: check chk:est-round-hundred
1. Làm tròn đến số tròn trăm gần nhất: 230, 470, 650, 819.
2. Làm tròn 449 đến số tròn trăm gần nhất. Làm tròn nó đến số tròn chục gần nhất.
3. Một số được làm tròn thành 600 khi bạn làm tròn đến số tròn trăm gần nhất. Số đó nhỏ nhất có thể là bao nhiêu? Lớn nhất là bao nhiêu?
:::
