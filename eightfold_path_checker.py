def evaluate_eightfold_practice(scores: dict) -> dict:
    # 팔정도 8가지 요소별 핵심 키워드 및 실천 가이드 매핑
    practice_guide = {
        "정견": ("바른 이해·관점", "집착이나 편견 없이 현상을 있는 그대로 바라보기"),
        "정사": ("바른 사유·의도", "탐욕·분노·어리석음에서 비롯된 생각을 걸러내기"),
        "정어": ("바른 말", "거짓말·비난·쓸데없는 잡담을 줄이고 진실하게 말하기"),
        "정업": ("바른 행위", "남을 해치지 않고 절제된 행동으로 하루를 채우기"),
        "정명": ("바른 생활", "정직하고 스스로 부끄럽지 않은 방식으로 일과 생활 이어가기"),
        "정진": ("바른 노력", "조급함이나 나태함에 치우치지 않고 꾸준히 힘쓰기"),
        "정념": ("바른 마음챙김", "지금 이 순간의 호흡·몸·감각·생각을 놓치지 않고 자각하기"),
        "정정": ("바른 집중·삼매", "산란한 마음을 가라앉히고 한 곳에 정신을 모으기"),
    }

    if not scores:
        raise ValueError("점수 데이터가 비어 있습니다.")

    for key, val in scores.items():
        if not (1 <= val <= 10):
            raise ValueError(f"'{key}' 점수는 1부터 10 사이의 정수여야 합니다.")

    total_score = sum(scores.values())
    average_score = round(total_score / len(scores), 2)

    # 가장 점수가 낮은 항목을 오늘의 핵심 수행 포인트로 선정
    lowest_item = min(scores.items(), key=lambda x: x[1])
    focus_key, focus_score = lowest_item
    meaning, tip = practice_guide.get(
        focus_key, ("수행 점검", "차분히 마음을 돌아보기")
    )

    return {
        "total_score": total_score,
        "average_score": average_score,
        "focus_key": focus_key,
        "focus_score": focus_score,
        "meaning": meaning,
        "tip": tip,
    }


def run_dharma_check() -> None:
    items = ["정견", "정사", "정어", "정업", "정명", "정진", "정념", "정정"]
    scores = {}

    try:
        print("오늘 하루 기준 팔정도 자가 점검 (1 ~ 10점 입력)")
        for item in items:
            val = int(input(f"- {item} 점수 (1~10) : "))
            scores[item] = val

        result = evaluate_eightfold_practice(scores)
        print(
            f"\n[총점: {result['total_score']}/80 | 평균: {result['average_score']}점 | "
            f"오늘의 수행 초점: {result['focus_key']} ({result['meaning']}, {result['focus_score']}점)]"
        )
        print(f"[실천 조언: {result['tip']}]")
    except ValueError as e:
        print(f"입력값을 확인해 주세요. 올바른 숫자를 입력해야 합니다. ({e})")


if __name__ == "__main__":
    run_dharma_check()

# 팔정도 점검 커밋 추가: 흔들리지 않는 기준을 세운다
