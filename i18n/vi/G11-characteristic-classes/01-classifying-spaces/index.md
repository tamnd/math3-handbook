---
title: "Phân thớ vectơ và không gian phân loại"
source: content/G11-characteristic-classes/01-classifying-spaces/index.md
source_hash: "2329043a"
translator: agent
reviewed_by: ""
---

Một phân thớ vectơ trên một không gian $X$ đặt một không gian vectơ trên mỗi điểm, và các không gian này thay đổi liên tục. Nếu mọi thớ nằm trong một không gian lớn $\mathbb{R}^N$, thì mỗi thớ là một điểm của không gian các $k$-phẳng trong $\mathbb{R}^N$. Vậy phân thớ cho một ánh xạ từ $X$ vào một đa tạp Grassmann. Chương này đảo ngược ý tưởng đó. Một ánh xạ vào một đa tạp Grassmann cho một phân thớ, các ánh xạ đồng luân cho các phân thớ đẳng cấu, và mỗi phân thớ đến từ một ánh xạ duy nhất sai khác một phép đồng luân. @fig:clsp-mobius vẽ ví dụ đầu tiên, dải Möbius. Các thớ của nó là các đường thẳng trong mặt phẳng, nên dải này cho một vòng trong không gian các đường thẳng.

::: figure fig:clsp-mobius {fig=g11-clsp-mobius width=0.97}
(a) Dải Möbius. Trên mỗi điểm $z$ của đường tròn, nó có một đường thẳng $L(z)$, được vẽ thành một đoạn ngắn. (b) Các đường thẳng $L(z)$ với tám điểm $z$ của đường tròn, tất cả được vẽ qua $0$. Khi $z$ đi hết một vòng, đường thẳng quay được nửa vòng. @sec:clsp-opening cho các công thức.
:::

Kết quả này biến một câu hỏi về phân thớ thành một câu hỏi về ánh xạ. Trên một mặt cầu ta đếm được các ánh xạ, vì một phân thớ trên $S^n$ là hai phân thớ tầm thường trên hai đĩa, được dán dọc theo đường xích đạo bằng một ánh xạ $S^{n-1} \to \mathrm{U}(k)$ hoặc $S^{n-1} \to SO(k)$. Trên $S^2$, các phân thớ phức được đếm bằng các số nguyên. Các phân thớ thực có định hướng với hạng ít nhất là $3$ chỉ có hai lớp.

Các đa tạp Grassmann là các phức CW, với các ô được đếm bằng các phân hoạch. Cấu trúc này là công cụ của Chương 2, chương dùng nó để tính đối đồng điều của các đa tạp Grassmann. Các nhóm đồng luân của các đa tạp Grassmann là các nhóm đồng luân của các nhóm trực giao và các nhóm unita, dịch đi một bậc. Điều này giải thích vì sao các hạng lớn có tính chất ổn định.

Nếu bạn tự đọc, hãy đọc các Mục 1.2 đến 1.6 trước. Các Mục 1.7 và 1.8 có các nhóm đồng luân, mà các Chương 8, 9 và 10 cần đến. Mục 1.9 chứng tỏ rằng mỗi đa tạp là một đáy tốt, nên các định lý đúng với mọi đa tạp.

## Mục tiêu

Sau chương này bạn có thể:

- dựng các phân thớ mới từ các phân thớ cũ, và cho một phân thớ một mêtric và một phân thớ bù;
- chứng minh rằng các ánh xạ đồng luân cho các phân thớ đẳng cấu;
- viết ra các ô Schubert của một đa tạp Grassmann, và đếm chúng bằng các phân hoạch;
- thay một phân thớ bằng một ánh xạ vào một đa tạp Grassmann, và một phân thớ có định hướng bằng một ánh xạ vào đa tạp Grassmann có định hướng;
- đếm các phân thớ trên $S^1$, $S^2$ và $S^3$ bằng các hàm dán;
- dùng dãy khớp đồng luân của một phân thớ, và tìm các miền mà trong đó một phân thớ tách ra được một phân thớ đường tầm thường;
- cho mỗi tập mở của $\mathbb{R}^N$ và mỗi đa tạp cấu trúc của một đáy tốt, và làm cho một phân thớ liên tục trên một đa tạp compact trở thành trơn.

## Kiến thức cần có

Từ G4 bạn cần [[vector-bundle|phân thớ vectơ]] cùng với các hàm chuyển của chúng (@thm:vbd-cocycle), [[pullback-bundle|phân thớ kéo lùi]] (@def:vbd-pullback), [[tautological-bundle|phân thớ tự nhiên]] (@def:vbd-tautological), [[grassmannian|đa tạp Grassmann]] (@def:smf-grassmannian) và [[clutching-function|hàm dán]] (@def:vbd-clutching). Từ G5 bạn cần [[cw-complex|phức CW]] (@def:cw-complex), [[homotopy-class-of-maps|lớp đồng luân]], [[fundamental-group|nhóm cơ bản]] và định lý xấp xỉ tế bào (@thm:cell-approximation). Từ G1 bạn cần [[paracompact-space|không gian paracompact]] và [[partition-of-unity|phân hoạch đơn vị]] (@thm:metz-partition). Từ G9 bạn cần định lý xấp xỉ Whitney (@thm:trnv-whitney-approximation), các phép nhúng (@thm:msrd-whitney), các ống (@thm:tubn-tubular) và bậc (@thm:oint-hopf-degree).
