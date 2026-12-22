---
title: "Đầy đủ hóa và bổ đề Artin-Rees"
source: content/A7-commutative-algebra/08-completion-artin-rees/index.md
source_hash: "51f07347"
translator: agent
reviewed_by: ""
---

Các số $2$, $7$, $57$ và $182$ là nghiệm của $x^2 = -1$ theo modulo $5$, $25$, $125$ và $625$. Mỗi số đồng dư với số đứng trước nó (@fig:acmp-opening). Không số nguyên nào là nghiệm của phương trình, thế nhưng bốn số này trông như các xấp xỉ của một nghiệm. Nghiệm này nằm trong vành nào, và vành đó còn nhớ được gì về $\mathbb{Z}$?

::: figure fig:acmp-opening {fig=a7-acmp-opening width=0.85}
Các lớp thặng dư modulo $5$, $25$ và $125$ vẽ thành một cây. Bên dưới một lớp $a$ modulo $5^n$ là năm lớp $a + 5^ns$ modulo $5^{n+1}$, chỉ vẽ dọc theo đường được đánh dấu. Đường $2, 7, 57$ gồm các căn bậc hai của $-1$. Điểm rỗng là căn còn lại modulo $5$, tức lớp $3$. Nhánh của nó không được vẽ.
:::

Nghiệm này nằm trong đầy đủ hóa của $\mathbb{Z}$ theo iđêan $(5)$, tức vành $\mathbb{Z}_5$ các số nguyên $5$-adic. Chương này dựng đầy đủ hóa của một vành $A$ bất kỳ theo một iđêan $I$ bất kỳ, như giới hạn ngược của các thương $A/I^n$. Với iđêan $(x)$ của $k[x]$, ta được vành $k[[x]]$ các chuỗi lũy thừa. Trên một vành Noether, phép đầy đủ hóa có tính chất tốt. Bổ đề Artin-Rees so sánh các lũy thừa của $I$ trong một môđun và trong một môđun con, và từ nó suy ra tính khớp của phép đầy đủ hóa cùng định lý giao Krull. Trong đầy đủ hóa của một vành địa phương, phương pháp Newton biến các nghiệm xấp xỉ thành nghiệm thật.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả tôpô $I$-adic của một môđun, và quyết định khi nào nó là Hausdorff;
- tính các đầy đủ hóa như $\mathbb{Z}_p$ và $k[[x]]$, bằng các chữ số và các chuỗi lũy thừa cắt cụt;
- phát biểu và chứng minh bổ đề Artin-Rees qua đại số Rees, và tìm độ dịch trong các ví dụ;
- chứng minh rằng phép đầy đủ hóa là khớp trên các môđun hữu hạn sinh trên một vành Noether, và nó là một tích tensor với $\hat{A}$;
- chứng minh rằng đầy đủ hóa của một vành Noether là Noether;
- dùng định lý giao Krull, và giải thích vì sao cần từng giả thiết;
- nâng một nghiệm đơn từ trường thặng dư lên một vành địa phương đầy đủ bằng phương pháp Newton.

## Kiến thức cần có

Từ A4 bạn cần [[noetherian-ring|vành Noether]] và [[noetherian-module|môđun Noether]] cùng [[hilbert-basis-theorem|định lý cơ sở Hilbert]] (Chương 11), và định lý phần dư Trung Hoa (Chương 7). Từ A5 bạn cần [[inverse-limit|giới hạn ngược]] (Chương 12). Từ A6 bạn cần [[tensor-product-modules|tích tensor]] của các môđun (Chương 5), [[local-ring|vành địa phương]] (Chương 9), và [[nakayama-lemma|bổ đề Nakayama]] cùng [[jacobson-radical|căn Jacobson]] (Chương 12). Từ cuốn sách này bạn cần [[ring-localization|địa phương hóa]] (Chương 2) và mẹo định thức (Chương 5).
