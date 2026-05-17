(define (domain ferry)
  (:requirements :strips)

  (:predicates
    (at ?car ?loc)
    (ferry-at ?loc)
    (in-ferry ?car)
  )

  (:action board
    :parameters (?car ?loc)
    :precondition (and
      (at ?car ?loc)
      (ferry-at ?loc)
    )
    :effect (and
      (in-ferry ?car)
      (not (at ?car ?loc))
    )
  )

  (:action sail
    :parameters (?from ?to)
    :precondition (ferry-at ?from)
    :effect (and
      (ferry-at ?to)
      (not (ferry-at ?from))
    )
  )

  (:action debark
    :parameters (?car ?loc)
    :precondition (and
      (in-ferry ?car)
      (ferry-at ?loc)
    )
    :effect (and
      (at ?car ?loc)
      (not (in-ferry ?car))
    )
  )
)