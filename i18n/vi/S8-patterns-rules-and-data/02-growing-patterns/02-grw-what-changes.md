---
title: Phần nào giữ nguyên, phần nào lớn thêm
source: content/S8-patterns-rules-and-data/02-growing-patterns/02-grw-what-changes.md
source_hash: "1f582576"
translator: agent
reviewed_by: ""
---

Lan muốn biết hình chữ thập số 10 cần bao nhiêu viên gạch. Bạn ấy có thể xếp các hình chữ thập 4, 5, 6 và cứ thế cho đến 10. Nhưng có một cách nhanh hơn: hãy nhìn xem mỗi hình chữ thập được tạo nên như thế nào. Trong @fig:grw-stays, viên gạch ở giữa màu sẫm, và các nhánh màu nhạt.

::: figure fig:grw-stays {fig=s8-grw-stays width=1}
Cũng các hình chữ thập đó, với viên gạch ở giữa màu sẫm và các nhánh màu nhạt. Mỗi hình chữ thập có 1 viên gạch ở giữa và 4 nhánh.
:::

Viên gạch ở giữa có trong mọi hình chữ thập. Nó giữ nguyên. Các nhánh lớn thêm: ở bước 1 mỗi nhánh có 1 viên gạch, ở bước 2 mỗi nhánh có 2 viên gạch, và ở bước 3 mỗi nhánh có 3 viên gạch. Vậy ở mỗi bước, một nhánh có số viên gạch bằng số thứ tự của bước.

::: example ex:grw-cross-ten (Hình chữ thập số 10)
Hình chữ thập số 10 có 1 viên gạch ở giữa và 4 nhánh, mỗi nhánh 10 viên. Tức là $1 + 4 \times 10 = 1 + 40 = 41$ viên gạch. Lan chỉ có 30 viên gạch, nên bạn ấy không thể xếp nó.
:::

Cách nhìn này dùng được cho nhiều mẫu tăng dần. Hãy tìm phần giữ nguyên. Rồi tìm các phần lớn thêm, và nói mỗi phần có bao nhiêu vật ở mỗi bước.

::: proposition prop:grw-parts (Giữ nguyên và lớn thêm)
Một mẫu tăng dần có một phần gồm $s$ vật giữ nguyên, và $g$ phần lớn thêm. Ở bước 1, mỗi phần lớn thêm có 1 vật, ở bước 2 nó có 2 vật, và cứ thế. Khi đó bước 10 có $s + g \times 10$ vật, và mỗi bước có nhiều hơn bước trước nó $g$ vật.
:::

::: proof (Vì sao lại như vậy)
Ở bước 10, mỗi phần trong $g$ phần lớn thêm có 10 vật. Tức là $g \times 10$ vật, và cùng với $s$ vật giữ nguyên thì thành $s + g \times 10$. Từ một bước sang bước tiếp theo, mỗi phần lớn thêm được thêm một vật. Có $g$ phần lớn thêm, nên bước đó được thêm $g$ vật.
:::

::: example ex:grw-corner-ten (Hình góc số 10 của Kim)
Trong các hình góc của Kim ở @fig:grw-dots, chấm ở góc giữ nguyên. 2 nhánh lớn thêm, và ở bước $n$ mỗi nhánh có $n$ chấm. Vậy bước 10 có $1 + 2 \times 10 = 21$ chấm.
:::

::: example ex:grw-which-cross (Hình chữ thập nào có 61 viên gạch?)
Một hình chữ thập có 1 viên gạch ở giữa và 4 nhánh. Nếu nó có 61 viên gạch, thì các nhánh có $61 - 1 = 60$ viên gạch. Mỗi nhánh trong 4 nhánh có $60 \div 4 = 15$ viên gạch. Vậy đó là hình chữ thập số 15.
:::

::: pitfall pit:grw-forget-middle (Quên viên gạch ở giữa)
Ben nói: “Hình chữ thập số 10 có 4 nhánh, mỗi nhánh 10 viên gạch. Vậy nó có 40 viên gạch.” Bạn ấy quên viên gạch ở giữa. Phần giữ nguyên có trong mọi bước, nên luôn phải cộng nó vào: $1 + 40 = 41$.
:::

::: check chk:grw-what-changes
1. Hình chữ thập số 20 có bao nhiêu viên gạch?
2. Hình góc số 50 của Kim có bao nhiêu chấm?
3. Hình chữ thập lớn nhất mà Lan có thể xếp bằng 30 viên gạch của bạn ấy là hình nào? Còn thừa bao nhiêu viên gạch?
:::
