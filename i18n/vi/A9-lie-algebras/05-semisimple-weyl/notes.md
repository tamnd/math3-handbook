---
title: "Ghi chú"
source: content/A9-lie-algebras/05-semisimple-weyl/notes.md
source_hash: "319d5811"
translator: agent
reviewed_by: ""
---

## Lịch sử

Weyl chứng minh tính hoàn toàn khả quy năm 1925 cho mọi nhóm nửa đơn, bằng tích phân trên một nhóm compact và thủ thuật unita [@weyl1925]. Định lý là một phát biểu của đại số, và chứng minh đầu tiên của nó dùng giải tích. Năm 1931 Casimir, một sinh viên vật lý, đưa ra toán tử của ông như một toán tử vi phân trên một nhóm [@casimir1931]. Năm 1935 Casimir và van der Waerden dùng nó cho chứng minh đại số đầu tiên [@casimirwaerden1935]. Chứng minh của Mục 5.5 là một chứng minh ngắn hơn của các sách về sau, trước hết xét một môđun con có đối chiều $1$. Bổ đề thứ nhất trong Mục 5.6 và bổ đề thứ hai trong Mục 5.7 mang tên J. H. C. Whitehead.

## Đi tiếp từ đây

Chương 6 cần ba kết quả của chương này. Phân tích Jordan trừu tượng cho các đại số con gồm các phần tử nửa đơn. Theo @thm:ssla-preserve-jordan các phần tử này tác động bằng các toán tử chéo hóa được lên mọi môđun. Theo @cor:ssla-integer-eigenvalues, các bộ ba trong $L$ cho các số nguyên, chúng trở thành các phần tử của ma trận Cartan. Các Chương 11 và 12 dùng định lý Weyl để đưa việc nghiên cứu mọi môđun về các môđun bất khả quy, và dùng phần tử Casimir cho công thức đặc trưng.

Trong Mathlib [@mathlib2026] phân tích Jordan-Chevalley là `Module.End.exists_isNilpotent_isSemisimple`. Với một đại số Lie trên một trường hoàn hảo có dạng Killing không suy biến, `LieAlgebra.IsKilling.isSemisimple_ad_of_mem_isCartanSubalgebra` nói rằng các phần tử của một đại số con Cartan là các phần tử nửa đơn. Phần tử Casimir, @thm:ssla-weyl và @prop:ssla-whitehead chưa có trong Mathlib.

## Sách khác

[@humphreys1972, Chapter II] chứng minh định lý Weyl trong Mục 6 của nó bằng cùng con đường, và nó đưa ra @prop:ssla-parts-in-l ở đó. [@erdmannwildon2006, Chapter 9] giới thiệu phân tích Jordan trừu tượng, và nó chứng minh định lý Weyl trong một phụ lục. [@jacobson1962, Chapter III] chứng minh các bổ đề của Whitehead và định lý Levi trên một trường bất kỳ có đặc số $0$.
